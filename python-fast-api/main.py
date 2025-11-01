import os
from dotenv import load_dotenv
from fastapi import FastAPI
from pydantic import BaseModel
from azure.identity import DefaultAzureCredential
from azure.core.credentials import AzureKeyCredential
from azure.ai.projects import AIProjectClient
from azure.ai.agents.models import ListSortOrder


# Load environment variables
load_dotenv()

# Initialize Foundry client
project = AIProjectClient(
    endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
    credential=DefaultAzureCredential(),
)
# Create FastAPI app
app = FastAPI()

# Request model
class ChatRequest(BaseModel):
    prompt: str

# Create agent once (reuse across requests)
agent = project.agents.create_agent(
    model="gpt-5-mini",
    name="stage4",
    instructions="You are a helpful writing assistant"
)

@app.post("/api/data")
async def run_agent(data: ChatRequest):
    # Create thread
    thread = project.agents.threads.create()

    # Add user message
    project.agents.messages.create(
        thread_id=thread.id,
        role="user",
        content=data.prompt
    )

    # Run agent
    run = project.agents.runs.create_and_process(
        thread_id=thread.id,
        agent_id=agent.id
    )

    if run.status == "failed":
        return {"error": f"Run failed: {run.last_error}"}

    # Get messages
    messages = project.agents.messages.list(
        thread_id=thread.id,
        order=ListSortOrder.ASCENDING
    )

    # Extract last message from agent
    response = None
    for message in messages:
        if message.run_id == run.id and message.text_messages:
            response = message.text_messages[-1].text.value

    return {
        "answer": response if response else "No response"
        # "thread_id": thread.id,
        # "run_id": run.id
    }

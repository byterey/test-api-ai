# Activate

.\venv\Scripts\Activate.ps1
pip install -r requirements.txt

## run your app

uvicorn main:app --reload

curl -X POST http://127.0.0.1:8000/api/data -H "Content-Type: application/json" -d '{"prompt": "Who were the founders of Microsoft?"}'

docker build -t foundry-api .
docker run -p 8000:8000 --env-file .env foundry-api

az webapp up --name python-fast-api --resource-group rg-user1-0853 --runtime "PYTHON:3.11" --location southeastasia

az webapp config appsettings set --name python-fast-api --resource-group rg-user1-0853 --settings AZURE_USE_MANAGED_IDENTITY=true

az webapp identity assign --name python-fast-api --resource-group rg-user1-0853

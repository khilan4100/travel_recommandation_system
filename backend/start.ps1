# VoyageAI Backend Startup Script
Write-Host "Starting VoyageAI Backend..." -ForegroundColor Blue
.\venv\Scripts\activate
python -m uvicorn main:app --host 0.0.0.0 --port 8000 --reload

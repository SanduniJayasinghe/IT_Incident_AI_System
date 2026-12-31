import os
import secrets
from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel
from src.incident_system import process_incident

app = FastAPI(title="IT Incident AI System")

API_ACCESS_KEY = os.getenv("APP_ACCESS_KEY", "change-this-key")

class IncidentRequest(BaseModel):
    description: str

@app.post("/incident")
def analyse_incident(request: IncidentRequest, x_api_key: str = Header(...)):
    if not secrets.compare_digest(x_api_key, API_ACCESS_KEY):
        raise HTTPException(status_code=401, detail="Unauthorised")
    if not request.description.strip():
        raise HTTPException(status_code=400, detail="Description is required")
    return process_incident(request.description)

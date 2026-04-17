from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from chat_flow import parse_user_input, get_flow_response
from datetime import datetime
import json
import os

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    message: str

class LeadRequest(BaseModel):
    email: str
    phone: str = None
    question: str

@app.post("/chat")
async def chat(request: ChatRequest):
    try:
        # Parse the user message to determine the conversation state
        next_state = parse_user_input(request.message)
        
        # Get the guided response with options
        response = get_flow_response(next_state)
        
        return response
    except Exception as e:
        return {
            "text": f"Error: {str(e)}",
            "options": ["Back to Menu"]
        }

@app.post("/capture-lead")
async def capture_lead(request: LeadRequest):
    """Capture lead information and trigger email/calendar"""
    try:
        lead_data = {
            "timestamp": datetime.now().isoformat(),
            "email": request.email,
            "phone": request.phone or "Not provided",
            "question": request.question
        }
        
        # Save to leads.json file
        leads_file = "leads.json"
        leads = []
        
        if os.path.exists(leads_file):
            with open(leads_file, "r") as f:
                try:
                    leads = json.load(f)
                except:
                    leads = []
        
        leads.append(lead_data)
        
        with open(leads_file, "w") as f:
            json.dump(leads, f, indent=2)
        
        # TODO: Send email to sales team
        # TODO: Create Calendly meeting link
        
        return {
            "status": "success",
            "message": "Lead captured! Check your email for next steps.",
            "lead_id": request.email
        }
    except Exception as e:
        return {
            "status": "error",
            "message": f"Error capturing lead: {str(e)}"
        }
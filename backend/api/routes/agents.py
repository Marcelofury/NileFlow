from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Optional, Dict, Any
from datetime import datetime

router = APIRouter()

# Models
class ChatMessage(BaseModel):
    role: str  # "user" or "assistant"
    content: str
    timestamp: datetime = datetime.utcnow()

class ChatRequest(BaseModel):
    message: str
    conversation_id: Optional[str] = None
    context: Optional[Dict[str, Any]] = None

class ChatResponse(BaseModel):
    response: str
    conversation_id: str
    actions_taken: List[Dict[str, Any]] = []
    suggested_actions: List[str] = []

class AgentTask(BaseModel):
    task_id: str
    description: str
    status: str
    created_at: datetime
    completed_at: Optional[datetime] = None
    result: Optional[Dict[str, Any]] = None

# Routes
@router.post("/chat")
async def chat_with_agent(message: ChatRequest):
    """Chat with AI agent using watsonx.ai"""
    
    try:
        # Import watsonx integration
        from integrations.watsonx_integration import watsonx_ai
        
        # Analyze user intent using watsonx.ai
        intent_result = watsonx_ai.analyze_intent(message.message)
        
        # Generate response based on intent
        intent = intent_result.get("intent", "unknown")
        confidence = intent_result.get("confidence", 0.0)
        
        if confidence < 0.5:
            response = "I'm not quite sure what you need. Could you please rephrase that?"
        elif intent == "report_generation":
            response = "I'll help you generate that report. Which type would you like? (weekly, monthly, attendance)"
        elif intent == "email_send":
            response = "I can send that email for you. Please provide the recipient and content."
        elif intent == "approval_request":
            response = "I'll create an approval workflow. What needs to be approved?"
        else:
            # Use watsonx.ai to generate a contextual response
            prompt = f"User said: '{message.message}'. Provide a helpful assistant response."
            response = watsonx_ai.generate_text(prompt, max_tokens=150)
        
        return {
            "response": response,
            "intent": intent,
            "confidence": confidence,
            "entities": intent_result.get("entities", {}),
            "suggested_actions": [
                {"label": "Generate Report", "action": "generate_report"},
                {"label": "Send Email", "action": "send_email"},
                {"label": "Create Workflow", "action": "create_workflow"}
            ]
        }
        
    except Exception as e:
        # Fallback to simple responses if watsonx is not configured
        user_message = message.message.lower()
        
        if "report" in user_message:
            response = "I'll help you generate that report. (Note: Configure watsonx for full AI capabilities)"
        elif "email" in user_message:
            response = "I can send that email for you. (Note: Configure watsonx for full AI capabilities)"
        else:
            response = f"I understand: {message.message}. (Note: Configure watsonx in .env for full AI)"
        
        return {
            "response": response,
            "intent": "general",
            "confidence": 0.5,
            "error": "Watsonx not configured. See WATSONX_SETUP.md",
            "suggested_actions": [
                {"label": "Generate Report", "action": "generate_report"},
                {"label": "Send Email", "action": "send_email"},
                {"label": "Create Workflow", "action": "create_workflow"}
            ]
        }

@router.get("/tasks", response_model=List[AgentTask])
async def list_agent_tasks(status: Optional[str] = None):
    """List AI agent tasks"""
    # TODO: Fetch from database
    
    return [
        {
            "task_id": "task_001",
            "description": "Generate and email weekly report",
            "status": "completed",
            "created_at": datetime.utcnow(),
            "completed_at": datetime.utcnow(),
            "result": {"status": "success", "email_sent": True}
        },
        {
            "task_id": "task_002",
            "description": "Process leave approval for John Doe",
            "status": "in_progress",
            "created_at": datetime.utcnow(),
            "completed_at": None,
            "result": None
        }
    ]

@router.get("/tasks/{task_id}", response_model=AgentTask)
async def get_agent_task(task_id: str):
    """Get agent task by ID"""
    # TODO: Fetch from database
    
    return {
        "task_id": task_id,
        "description": "Generate and email weekly report",
        "status": "completed",
        "created_at": datetime.utcnow(),
        "completed_at": datetime.utcnow(),
        "result": {"status": "success", "email_sent": True}
    }

@router.post("/voice")
async def process_voice_input(audio_data: bytes):
    """Process voice input via IBM Watson Speech-to-Text"""
    # TODO: Integrate with IBM Watson STT
    # TODO: Process through chat endpoint
    
    return {
        "transcription": "Generate last week's report and send to director",
        "confidence": 0.95,
        "processing": True
    }

@router.get("/capabilities")
async def get_agent_capabilities():
    """Get list of agent capabilities"""
    return {
        "capabilities": [
            {
                "id": "email_automation",
                "name": "Email Automation",
                "description": "Send, reply, and manage emails automatically",
                "actions": ["send_email", "reply_to_email", "schedule_email"]
            },
            {
                "id": "report_generation",
                "name": "Report Generation",
                "description": "Generate reports from various data sources",
                "actions": ["generate_report", "schedule_report", "export_report"]
            },
            {
                "id": "approval_workflows",
                "name": "Approval Workflows",
                "description": "Manage approval processes",
                "actions": ["request_approval", "approve", "reject", "notify"]
            },
            {
                "id": "task_coordination",
                "name": "Task Coordination",
                "description": "Assign and track tasks across teams",
                "actions": ["assign_task", "update_task", "send_reminder"]
            },
            {
                "id": "file_management",
                "name": "File Management",
                "description": "Organize and manage documents",
                "actions": ["organize_files", "convert_document", "share_file"]
            }
        ]
    }

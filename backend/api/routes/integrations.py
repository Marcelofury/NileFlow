from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Optional, Dict, Any
from datetime import datetime
from enum import Enum

router = APIRouter()

# Enums
class IntegrationType(str, Enum):
    GMAIL = "gmail"
    GOOGLE_SHEETS = "google_sheets"
    GOOGLE_DRIVE = "google_drive"
    SLACK = "slack"
    MICROSOFT_TEAMS = "microsoft_teams"
    OUTLOOK = "outlook"
    TRELLO = "trello"
    NOTION = "notion"

class IntegrationStatus(str, Enum):
    CONNECTED = "connected"
    DISCONNECTED = "disconnected"
    ERROR = "error"
    PENDING = "pending"

# Models
class Integration(BaseModel):
    id: str
    type: IntegrationType
    name: str
    status: IntegrationStatus
    connected_at: Optional[datetime] = None
    last_sync: Optional[datetime] = None
    config: Dict[str, Any] = {}

class IntegrationConnect(BaseModel):
    type: IntegrationType
    credentials: Dict[str, Any]

# Routes
@router.get("/", response_model=List[Integration])
async def list_integrations():
    """List all integrations"""
    return [
        {
            "id": "int_gmail_001",
            "type": IntegrationType.GMAIL,
            "name": "Gmail",
            "status": IntegrationStatus.CONNECTED,
            "connected_at": datetime.utcnow(),
            "last_sync": datetime.utcnow(),
            "config": {"email": "user@example.com"}
        },
        {
            "id": "int_sheets_001",
            "type": IntegrationType.GOOGLE_SHEETS,
            "name": "Google Sheets",
            "status": IntegrationStatus.CONNECTED,
            "connected_at": datetime.utcnow(),
            "last_sync": datetime.utcnow(),
            "config": {}
        },
        {
            "id": "int_slack_001",
            "type": IntegrationType.SLACK,
            "name": "Slack",
            "status": IntegrationStatus.DISCONNECTED,
            "connected_at": None,
            "last_sync": None,
            "config": {}
        }
    ]

@router.post("/connect", response_model=Integration)
async def connect_integration(integration: IntegrationConnect):
    """Connect a new integration"""
    # TODO: Handle OAuth flow
    # TODO: Store credentials securely
    
    return {
        "id": f"int_{integration.type}_new",
        "type": integration.type,
        "name": integration.type.value.replace("_", " ").title(),
        "status": IntegrationStatus.CONNECTED,
        "connected_at": datetime.utcnow(),
        "last_sync": None,
        "config": {}
    }

@router.delete("/{integration_id}")
async def disconnect_integration(integration_id: str):
    """Disconnect an integration"""
    # TODO: Revoke OAuth tokens
    # TODO: Delete from database
    
    return {"message": f"Integration {integration_id} disconnected successfully"}

@router.get("/gmail/messages")
async def get_gmail_messages(limit: int = 10):
    """Get Gmail messages"""
    # TODO: Integrate with Gmail API
    
    return {
        "messages": [
            {
                "id": "msg_001",
                "subject": "Weekly Report Request",
                "from": "manager@company.com",
                "date": datetime.utcnow().isoformat(),
                "snippet": "Can you send me last week's report?"
            }
        ],
        "total": 1
    }

@router.post("/gmail/send")
async def send_gmail_message(
    to: str,
    subject: str,
    body: str,
    cc: Optional[str] = None
):
    """Send email via Gmail"""
    # TODO: Integrate with Gmail API
    
    return {
        "message_id": "msg_sent_001",
        "status": "sent",
        "to": to,
        "subject": subject
    }

@router.get("/sheets/{sheet_id}/data")
async def get_sheet_data(sheet_id: str, range: str = "A1:Z1000"):
    """Get data from Google Sheets"""
    # TODO: Integrate with Google Sheets API
    
    return {
        "sheet_id": sheet_id,
        "range": range,
        "values": [
            ["Name", "Email", "Department"],
            ["John Doe", "john@example.com", "Engineering"],
            ["Jane Smith", "jane@example.com", "Marketing"]
        ]
    }

@router.post("/sheets/{sheet_id}/data")
async def update_sheet_data(
    sheet_id: str,
    range: str,
    values: List[List[Any]]
):
    """Update data in Google Sheets"""
    # TODO: Integrate with Google Sheets API
    
    return {
        "sheet_id": sheet_id,
        "range": range,
        "updated_cells": len(values),
        "status": "success"
    }

@router.post("/slack/message")
async def send_slack_message(channel: str, text: str):
    """Send message to Slack"""
    # TODO: Integrate with Slack API
    
    return {
        "channel": channel,
        "message_id": "slack_msg_001",
        "status": "sent"
    }

@router.get("/drive/files")
async def list_drive_files(folder_id: Optional[str] = None, limit: int = 10):
    """List Google Drive files"""
    # TODO: Integrate with Google Drive API
    
    return {
        "files": [
            {
                "id": "file_001",
                "name": "Weekly Report.pdf",
                "type": "application/pdf",
                "size": 1024000,
                "modified": datetime.utcnow().isoformat()
            }
        ],
        "total": 1
    }

@router.get("/available")
async def get_available_integrations():
    """Get list of available integrations"""
    return {
        "integrations": [
            {
                "type": "gmail",
                "name": "Gmail",
                "description": "Send and receive emails",
                "icon": "📧",
                "oauth_required": True
            },
            {
                "type": "google_sheets",
                "name": "Google Sheets",
                "description": "Read and write spreadsheet data",
                "icon": "📊",
                "oauth_required": True
            },
            {
                "type": "google_drive",
                "name": "Google Drive",
                "description": "Manage files and folders",
                "icon": "📁",
                "oauth_required": True
            },
            {
                "type": "slack",
                "name": "Slack",
                "description": "Team communication and collaboration",
                "icon": "💬",
                "oauth_required": True
            },
            {
                "type": "microsoft_teams",
                "name": "Microsoft Teams",
                "description": "Team collaboration",
                "icon": "👥",
                "oauth_required": True
            },
            {
                "type": "outlook",
                "name": "Outlook",
                "description": "Email and calendar management",
                "icon": "📬",
                "oauth_required": True
            }
        ]
    }

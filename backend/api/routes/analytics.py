from fastapi import APIRouter
from pydantic import BaseModel
from typing import List, Dict, Any
from datetime import datetime, timedelta

router = APIRouter()

# Models
class WorkflowMetrics(BaseModel):
    total_workflows: int
    active_workflows: int
    total_executions: int
    successful_executions: int
    failed_executions: int
    avg_execution_time: float  # in seconds

class TaskMetrics(BaseModel):
    total_tasks: int
    completed_tasks: int
    pending_tasks: int
    failed_tasks: int
    avg_completion_time: float  # in hours

class TimeSeriesData(BaseModel):
    timestamp: datetime
    value: float

# Routes
@router.get("/overview")
async def get_analytics_overview():
    """Get overall analytics overview"""
    return {
        "time_saved": {
            "total_hours": 156.5,
            "this_week": 28.3,
            "this_month": 120.7
        },
        "workflows": {
            "total": 15,
            "active": 12,
            "success_rate": 94.2
        },
        "tasks": {
            "completed_today": 42,
            "pending": 8,
            "avg_completion_time": 2.3
        },
        "integrations": {
            "connected": 5,
            "total_available": 8
        }
    }

@router.get("/workflows/metrics", response_model=WorkflowMetrics)
async def get_workflow_metrics():
    """Get workflow execution metrics"""
    return {
        "total_workflows": 15,
        "active_workflows": 12,
        "total_executions": 342,
        "successful_executions": 322,
        "failed_executions": 20,
        "avg_execution_time": 12.5
    }

@router.get("/tasks/metrics", response_model=TaskMetrics)
async def get_task_metrics():
    """Get task completion metrics"""
    return {
        "total_tasks": 856,
        "completed_tasks": 798,
        "pending_tasks": 48,
        "failed_tasks": 10,
        "avg_completion_time": 2.8
    }

@router.get("/time-series/executions")
async def get_execution_time_series(days: int = 7):
    """Get workflow execution time series data"""
    # Generate mock data
    data = []
    for i in range(days):
        data.append({
            "timestamp": (datetime.utcnow() - timedelta(days=days-i-1)).isoformat(),
            "value": 30 + (i * 5) + (i % 3 * 10)
        })
    
    return {
        "period": f"last_{days}_days",
        "data": data
    }

@router.get("/time-series/time-saved")
async def get_time_saved_series(days: int = 30):
    """Get time saved time series data"""
    # Generate mock data
    data = []
    for i in range(days):
        data.append({
            "timestamp": (datetime.utcnow() - timedelta(days=days-i-1)).isoformat(),
            "value": 3.5 + (i % 7) * 0.8
        })
    
    return {
        "period": f"last_{days}_days",
        "unit": "hours",
        "data": data
    }

@router.get("/top-workflows")
async def get_top_workflows(limit: int = 5):
    """Get most executed workflows"""
    return {
        "workflows": [
            {
                "id": "wf_001",
                "name": "Weekly Report Generator",
                "executions": 48,
                "success_rate": 97.9,
                "time_saved_hours": 24.0
            },
            {
                "id": "wf_002",
                "name": "Leave Approval Flow",
                "executions": 36,
                "success_rate": 100.0,
                "time_saved_hours": 12.0
            },
            {
                "id": "wf_003",
                "name": "Invoice Processing",
                "executions": 28,
                "success_rate": 92.9,
                "time_saved_hours": 18.7
            }
        ]
    }

@router.get("/integration-usage")
async def get_integration_usage():
    """Get integration usage statistics"""
    return {
        "integrations": [
            {
                "type": "gmail",
                "name": "Gmail",
                "total_calls": 1247,
                "success_rate": 98.5,
                "last_used": datetime.utcnow().isoformat()
            },
            {
                "type": "google_sheets",
                "name": "Google Sheets",
                "total_calls": 856,
                "success_rate": 99.2,
                "last_used": datetime.utcnow().isoformat()
            },
            {
                "type": "slack",
                "name": "Slack",
                "total_calls": 432,
                "success_rate": 97.8,
                "last_used": datetime.utcnow().isoformat()
            }
        ]
    }

@router.get("/user-activity")
async def get_user_activity():
    """Get user activity statistics"""
    return {
        "total_users": 24,
        "active_today": 18,
        "active_this_week": 22,
        "most_active_users": [
            {
                "user_id": "user_001",
                "name": "John Doe",
                "workflows_created": 5,
                "tasks_completed": 127
            },
            {
                "user_id": "user_002",
                "name": "Jane Smith",
                "workflows_created": 3,
                "tasks_completed": 98
            }
        ]
    }

@router.get("/reports/weekly")
async def generate_weekly_report():
    """Generate weekly analytics report"""
    return {
        "report_id": "report_week_001",
        "period": {
            "start": (datetime.utcnow() - timedelta(days=7)).isoformat(),
            "end": datetime.utcnow().isoformat()
        },
        "summary": {
            "workflows_executed": 156,
            "tasks_completed": 342,
            "time_saved_hours": 78.3,
            "success_rate": 95.8,
            "cost_savings": 1566.0  # USD
        },
        "highlights": [
            "Weekly Report Generator saved 24 hours this week",
            "Success rate improved by 2.3% from last week",
            "3 new workflows created"
        ]
    }

from fastapi import APIRouter
from src.types.schemas import AgentCapability, AgentType
from typing import List

router = APIRouter(prefix="/agents", tags=["agents"])

@router.get("/capabilities", response_model=List[AgentCapability])
async def get_agent_capabilities():
    """Get all available agent capabilities"""
    return [
        AgentCapability(
            agent_type=AgentType.orchestrator,  # Changed from ROUTER
            name="Orchestrator Agent",
            description="Routes queries to appropriate specialized agents",
            capabilities=[
                "Intent detection",
                "Agent routing",
                "Multi-language support",
                "Context management"
            ]
        ),
        AgentCapability(
            agent_type=AgentType.intent,
            name="Intent Detection Agent",
            description="Identifies user intent from messages",
            capabilities=[
                "Program inquiry detection",
                "Eligibility check detection",
                "Fee inquiry detection",
                "Application status detection"
            ]
        ),
        AgentCapability(
            agent_type=AgentType.information,
            name="Information Retrieval Agent",
            description="Fetches information from database",
            capabilities=[
                "Program details",
                "Fee information",
                "Eligibility criteria",
                "Important dates",
                "FAQs"
            ]
        ),
        AgentCapability(
            agent_type=AgentType.application,
            name="Application Agent",
            description="Handles application submission and tracking",
            capabilities=[
                "Application submission",
                "Document upload",
                "Status tracking",
                "Payment processing"
            ]
        ),
        AgentCapability(
            agent_type=AgentType.language,
            name="Language Translation Agent",
            description="Handles multilingual support",
            capabilities=[
                "English",
                "Hindi",
                "Telugu",
                "Tamil",
                "Bengali"
            ]
        )
    ]

@router.get("/status")
async def get_agents_status():
    """Get status of all agents"""
    return {
        "status": "operational",
        "agents": {
            "orchestrator": "active",
            "intent": "active",
            "information": "active",
            "application": "active",
            "language": "active"
        }
    }

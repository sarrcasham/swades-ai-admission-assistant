from groq import Groq
from sqlalchemy.orm import Session
from src.types.schemas import StudentContext
from src.tools.university_tools import (
    get_campus_info, get_faqs
)
from src.utils.logger import get_logger

logger = get_logger(__name__)

client = Groq()

SUPPORT_SYSTEM_PROMPT = """You are a campus support officer for Manipal Institute of Technology (MIT).
You help students with:
- Campus facilities and amenities
- Hostel information
- Placement statistics
- FAQ answers
- General inquiries
- Complaints and escalations

Be friendly, informative, and helpful.
Respond in the student's preferred language ({language}).
Keep responses concise (max 300 words)."""

def support_agent(
    message: str,
    intent: str,
    context: StudentContext,
    db: Session
) -> str:
    """Support agent response"""
    try:
        tool_data = ""
        
        if intent == "CAMPUS_INFO" or any(word in message.lower() for word in ["campus", "hostel", "facility"]):
            campus_info = get_campus_info(db)
            tool_data += f"Campus information: {str(campus_info)}\n"
        
        if intent == "FAQ":
            faqs = get_faqs(db, context.language)
            tool_data += f"Relevant FAQs: {str(faqs)}\n"
        
        system_prompt = SUPPORT_SYSTEM_PROMPT.format(language=context.language)
        
        response = client.messages.create(
            model="mixtral-8x7b-32768",
            max_tokens=800,
            system=system_prompt,
            messages=[
                {
                    "role": "user",
                    "content": f"{tool_data}\n\nStudent query: {message}"
                }
            ]
        )
        
        return response.content[0].text if response.content else ""
    except Exception as e:
        logger.error(f"Support agent error: {e}")
        return "I'm sorry, I couldn't process that request. Please try again or contact support."

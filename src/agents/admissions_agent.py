from groq import Groq
from sqlalchemy.orm import Session
from src.types.schemas import StudentContext
from src.tools.university_tools import (
    get_program_details, check_eligibility, get_application_status
)
from src.utils.logger import get_logger

logger = get_logger(__name__)

client = Groq()

ADMISSIONS_SYSTEM_PROMPT = """You are an admissions counselor for Manipal Institute of Technology (MIT).
You help students with:
- Program information and specializations
- Eligibility requirements
- Admission criteria
- Application status
- Important dates and deadlines

Use the provided data to give accurate responses. Be helpful, accurate, and encouraging.
Respond in the student's preferred language ({language}).
Keep responses concise and informative (max 300 words)."""

def admissions_agent(
    message: str,
    intent: str,
    context: StudentContext,
    db: Session
) -> str:
    """Admissions agent response"""
    try:
        tool_data = ""
        
        if intent in ["PROGRAM_INFO", "ELIGIBILITY"] or "program" in message.lower():
            programs = get_program_details(db)
            tool_data += f"Available programs: {str(programs)}\n"
        
        if intent == "ELIGIBILITY" or "eligible" in message.lower():
            eligibility = check_eligibility(db, context.student_id)
            tool_data += f"Eligibility status: {str(eligibility)}\n"
        
        if intent == "APPLICATION_STATUS":
            app_status = get_application_status(db, context.student_id)
            tool_data += f"Application status: {str(app_status)}\n"
        
        system_prompt = ADMISSIONS_SYSTEM_PROMPT.format(language=context.language)
        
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
        logger.error(f"Admissions agent error: {e}")
        return "I'm sorry, I couldn't process that request. Please try again or contact support."

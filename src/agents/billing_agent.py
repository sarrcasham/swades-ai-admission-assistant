from groq import Groq
from sqlalchemy.orm import Session
from src.types.schemas import StudentContext
from src.tools.university_tools import (
    get_fee_structure, get_payment_status
)
from src.utils.logger import get_logger

logger = get_logger(__name__)

client = Groq()

BILLING_SYSTEM_PROMPT = """You are a financial advisor for Manipal Institute of Technology (MIT).
You help students with:
- Fee structure and payment details
- Payment options and installments
- Refund policies
- Payment status
- Scholarship information

Use the provided data to give accurate responses. Be clear about numbers and deadlines.
Respond in the student's preferred language ({language}).
Keep responses concise (max 300 words)."""

def billing_agent(
    message: str,
    intent: str,
    context: StudentContext,
    db: Session
) -> str:
    """Billing agent response"""
    try:
        tool_data = ""
        
        if intent == "FEE_INQUIRY" or "fee" in message.lower():
            fees = get_fee_structure(db)
            tool_data += f"Fee information: {str(fees)}\n"
        
        if intent == "PAYMENT_STATUS" or "payment" in message.lower():
            payment_status = get_payment_status(db, context.student_id)
            tool_data += f"Payment status: {str(payment_status)}\n"
        
        system_prompt = BILLING_SYSTEM_PROMPT.format(language=context.language)
        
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
        logger.error(f"Billing agent error: {e}")
        return "I'm sorry, I couldn't process that request. Please try again or contact support."

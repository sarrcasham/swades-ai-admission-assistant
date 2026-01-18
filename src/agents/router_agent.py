from groq import Groq
import json
from src.types.schemas import StudentContext, RouterDecision, IntentType
from src.utils.logger import get_logger

logger = get_logger(__name__)

client = Groq()  # Uses GROQ_API_KEY env variable

INTENT_SYSTEM_PROMPT = """You are a routing agent for a university enrollment system. Analyze the user's message and determine:
1. The intent (PROGRAM_INFO, ELIGIBILITY, FEE_INQUIRY, PAYMENT_STATUS, CAMPUS_INFO, FAQ, COMPLAINT, APPLICATION_STATUS, GENERAL)
2. The best agent to handle it
3. Your confidence level (0-1)

Respond ONLY in valid JSON format with NO additional text:
{
  "intent": "INTENT_NAME",
  "targetAgent": "admissions|billing|support",
  "confidence": 0.95,
  "reasoning": "brief explanation"
}

Intent mappings:
- PROGRAM_INFO, ELIGIBILITY, APPLICATION_STATUS → admissions
- FEE_INQUIRY, PAYMENT_STATUS, REFUND → billing
- CAMPUS_INFO, FAQ, COMPLAINT, GENERAL → support

If you cannot parse the intent, respond with:
{
  "intent": "GENERAL",
  "targetAgent": "support",
  "confidence": 0.3,
  "reasoning": "Unable to determine specific intent"
}
"""

def route_query(message: str, context: StudentContext) -> RouterDecision:
    """Route query to appropriate agent"""
    try:
        response = client.messages.create(
            model="mixtral-8x7b-32768",
            max_tokens=300,
            system=INTENT_SYSTEM_PROMPT,
            messages=[
                {
                    "role": "user",
                    "content": f'User message in {context.language}: "{message}"'
                }
            ]
        )
        
        content = response.content[0].text if response.content else ""
        
        # Parse JSON response
        parsed = json.loads(content)
        
        return RouterDecision(
            intent=parsed.get("intent", "GENERAL"),
            target_agent=parsed.get("targetAgent", "support"),
            confidence=parsed.get("confidence", 0.5),
            reasoning=parsed.get("reasoning", "Routed based on content analysis")
        )
    except json.JSONDecodeError:
        logger.warning(f"Failed to parse router response: {content}")
        return RouterDecision(
            intent="GENERAL",
            target_agent="support",
            confidence=0.3,
            reasoning="Failed to parse intent, routing to support"
        )
    except Exception as e:
        logger.error(f"Router agent error: {e}")
        return RouterDecision(
            intent="ERROR",
            target_agent="support",
            confidence=0.1,
            reasoning="Error in routing, escalating to support"
        )

def detect_language(message: str) -> str:
    """Detect language from message"""
    language_patterns = {
        "hi": r"[\u0900-\u097F]",  # Devanagari (Hindi/Marathi)
        "ta": r"[\u0B80-\u0BFF]",  # Tamil
        "te": r"[\u0C00-\u0C7F]",  # Telugu
        "gu": r"[\u0A80-\u0AFF]",  # Gujarati
        "ml": r"[\u0D00-\u0D7F]",  # Malayalam
    }
    
    import re
    for lang, pattern in language_patterns.items():
        if re.search(pattern, message):
            return lang
    
    return "en"  # Default to English

from src.types.schemas import IntentType
from typing import Optional

class IntentAgent:
    """Detects user intent from message"""
    
    def __init__(self):
        self.intent_keywords = {
            IntentType.program_inquiry: ["program", "course", "degree", "available", "offer", "study"],
            IntentType.eligibility_check: ["eligible", "eligibility", "qualify", "criteria", "requirement"],
            IntentType.fee_inquiry: ["fee", "cost", "price", "tuition", "payment", "scholarship"],
            IntentType.application_status: ["status", "application", "submitted", "progress"],
            IntentType.admission_process: ["process", "apply", "admission", "how to", "steps", "procedure"],
            IntentType.important_dates: ["date", "deadline", "when", "schedule", "timeline"],
            IntentType.general_query: ["help", "info", "tell me", "what is", "contact"]
        }
    
    async def detect_intent(self, message: str) -> IntentType:
        """Detect intent from user message"""
        message_lower = message.lower()
        
        # Score each intent based on keyword matches
        scores = {}
        for intent, keywords in self.intent_keywords.items():
            score = sum(1 for keyword in keywords if keyword in message_lower)
            scores[intent] = score
        
        # Return intent with highest score, default to general_query
        if max(scores.values()) == 0:
            return IntentType.general_query
        
        return max(scores, key=scores.get)

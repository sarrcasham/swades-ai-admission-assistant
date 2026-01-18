from sqlalchemy.orm import Session
from src.agents.intent_agent import IntentAgent
from src.agents.information_agent import InformationAgent
from src.agents.language_agent import LanguageAgent

class AgentOrchestrator:
    """
    Main orchestrator that coordinates all agents
    """
    
    def __init__(self):
        # ← AGENT INITIALIZATION HAPPENS HERE
        self.intent_agent = IntentAgent()
        self.info_agent = InformationAgent()
        self.language_agent = LanguageAgent()
    
    async def process_message(
        self, 
        message: str, 
        student_id: str, 
        language: str,
        db: Session
    ) -> str:
        """
        Process user message through agent pipeline
        """
        
        # Step 1: Translate to English if needed
        if language != "en":
            message_en = await self.language_agent.translate_to_english(message, language)
        else:
            message_en = message
        
        # Step 2: Detect intent
        intent = await self.intent_agent.detect_intent(message_en)
        
        # Step 3: Get information based on intent
        response_en = await self.info_agent.get_response(
            intent=intent,
            message=message_en,
            student_id=student_id,
            db=db
        )
        
        # Step 4: Translate response back if needed
        if language != "en":
            response = await self.language_agent.translate_from_english(response_en, language)
        else:
            response = response_en
        
        return response

from sqlalchemy.orm import Session
from src.db.models import ProgramModel, FAQModel, ImportantDateModel
from src.types.schemas import IntentType

class InformationAgent:
    """Retrieves information from database"""
    
    async def get_response(
        self, 
        intent: IntentType, 
        message: str, 
        student_id: str,
        db: Session
    ) -> str:
        """Get response based on intent"""
        
        if intent == IntentType.program_inquiry:
            return await self._get_programs(db)
        
        elif intent == IntentType.fee_inquiry:
            return await self._get_fees(db)
        
        elif intent == IntentType.eligibility_check:
            return await self._get_eligibility(db)
        
        elif intent == IntentType.admission_process:
            return await self._get_admission_process(db)
        
        elif intent == IntentType.important_dates:
            return await self._get_important_dates(db)
        
        else:
            return await self._get_general_info(db)
    
    async def _get_programs(self, db: Session) -> str:
        programs = db.query(ProgramModel).all()
        if not programs:
            return "We currently have no programs available."
        
        response = "Here are our available programs:\n\n"
        for prog in programs:
            response += f"• {prog.name} ({prog.code})\n"
            response += f"  Duration: {prog.duration} years\n"
            response += f"  Fees: ₹{prog.annual_fees:,.0f}/year\n"
            response += f"  Seats Available: {prog.seats_available}/{prog.total_seats}\n\n"
        
        return response
    
    async def _get_fees(self, db: Session) -> str:
        programs = db.query(ProgramModel).all()
        response = "Program Fees:\n\n"
        for prog in programs:
            response += f"• {prog.name}: ₹{prog.annual_fees:,.0f}/year\n"
        return response
    
    async def _get_eligibility(self, db: Session) -> str:
        return "Eligibility criteria vary by program. Generally:\n\n" \
               "• Engineering Programs: 75-90% in 12th with PCM (Physics, Chemistry, Math)\n" \
               "• Management Programs: 50% in 12th (any stream)\n\n" \
               "Please specify which program you're interested in for detailed criteria."
    
    async def _get_admission_process(self, db: Session) -> str:
        return "Admission Process:\n\n" \
               "1. Fill the online application form\n" \
               "2. Appear for the entrance examination\n" \
               "3. Await results declaration\n" \
               "4. Participate in counseling based on merit\n" \
               "5. Complete document verification\n" \
               "6. Pay the admission fee\n\n" \
               "For more details, visit our admissions portal."
    
    async def _get_important_dates(self, db: Session) -> str:
        dates = db.query(ImportantDateModel).order_by(ImportantDateModel.event_date).all()
        if not dates:
            return "Important dates will be announced soon."
        
        response = "Important Dates:\n\n"
        for date in dates:
            response += f"• {date.event_name}: {date.event_date.strftime('%d %B %Y')}\n"
        return response
    
    async def _get_general_info(self, db: Session) -> str:
        faqs = db.query(FAQModel).filter(FAQModel.language == "en").limit(3).all()
        if faqs:
            response = "Here are some frequently asked questions:\n\n"
            for faq in faqs:
                response += f"Q: {faq.question}\nA: {faq.answer}\n\n"
            return response
        return "How can I assist you with university admissions?"

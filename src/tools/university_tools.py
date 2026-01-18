from sqlalchemy.orm import Session
from src.db.models import (
    ProgramModel, ProspectiveStudentModel, ApplicationModel,
    PaymentModel, ImportantDateModel, FAQModel
)
from src.utils.logger import get_logger

logger = get_logger(__name__)

# ===== Program Tools =====

def get_program_details(db: Session, program_id: str = None):
    """Get program details"""
    try:
        if program_id:
            program = db.query(ProgramModel).filter(
                ProgramModel.id == program_id
            ).first()
            if program:
                return {
                    "id": program.id,
                    "name": program.name,
                    "code": program.code,
                    "duration": program.duration,
                    "category": program.category,
                    "total_seats": program.total_seats,
                    "seats_available": program.seats_available,
                    "cutoff_score": program.cutoff_score,
                    "annual_fees": program.annual_fees,
                    "specializations": program.specializations
                }
            return None
        
        # Get all programs
        programs = db.query(ProgramModel).all()
        return [
            {
                "id": p.id,
                "name": p.name,
                "code": p.code,
                "duration": p.duration,
                "category": p.category,
                "total_seats": p.total_seats,
                "seats_available": p.seats_available,
                "cutoff_score": p.cutoff_score,
                "annual_fees": p.annual_fees,
                "specializations": p.specializations
            }
            for p in programs
        ]
    except Exception as e:
        logger.error(f"Error fetching program details: {e}")
        return []

# ===== Eligibility Tools =====

def check_eligibility(db: Session, student_id: str):
    """Check student eligibility for programs"""
    try:
        student = db.query(ProspectiveStudentModel).filter(
            ProspectiveStudentModel.id == student_id
        ).first()
        
        if not student or not student.qualifications:
            return {
                "eligible": False,
                "reason": "No qualification data found"
            }
        
        qual = student.qualifications[0]
        
        # Get all programs with eligibility criteria
        programs = db.query(ProgramModel).all()
        
        eligible_programs = []
        for prog in programs:
            if not prog.eligibility_criteria:
                continue
            
            if (qual.twelfth_percentage >= prog.eligibility_criteria.min_percentage_12th and
                qual.entrance_exam_score >= prog.eligibility_criteria.min_entrance_score):
                eligible_programs.append({
                    "name": prog.name,
                    "code": prog.code,
                    "cutoff": prog.cutoff_score,
                    "seats_available": prog.seats_available
                })
        
        return {
            "eligible": len(eligible_programs) > 0,
            "qualification_score": qual.entrance_exam_score,
            "percentile_12th": qual.twelfth_percentage,
            "eligible_programs": eligible_programs
        }
    except Exception as e:
        logger.error(f"Error checking eligibility: {e}")
        return {"eligible": False, "reason": "Error checking eligibility"}

# ===== Fee Tools =====

def get_fee_structure(db: Session, program_id: str = None):
    """Get fee structure"""
    try:
        if program_id:
            program = db.query(ProgramModel).filter(
                ProgramModel.id == program_id
            ).first()
            if program:
                return {
                    "program_name": program.name,
                    "annual_fees": program.annual_fees,
                    "duration": program.duration,
                    "total_cost": program.annual_fees * program.duration
                }
            return None
        
        # Get all programs fee structure
        programs = db.query(ProgramModel).all()
        return [
            {
                "id": p.id,
                "name": p.name,
                "annual_fees": p.annual_fees,
                "total_cost": p.annual_fees * p.duration
            }
            for p in programs
        ]
    except Exception as e:
        logger.error(f"Error fetching fee structure: {e}")
        return []

# ===== Payment Tools =====

def get_payment_status(db: Session, student_id: str):
    """Get payment status"""
    try:
        payments = db.query(PaymentModel).filter(
            PaymentModel.student_id == student_id
        ).all()
        
        total_amount = sum(p.amount for p in payments)
        paid_amount = sum(p.amount for p in payments if p.status == "completed")
        
        return {
            "total_amount": total_amount,
            "paid_amount": paid_amount,
            "pending_amount": total_amount - paid_amount,
            "payments": [
                {
                    "type": p.payment_type,
                    "amount": p.amount,
                    "status": p.status,
                    "due_date": p.due_date.isoformat() if p.due_date else None
                }
                for p in payments
            ]
        }
    except Exception as e:
        logger.error(f"Error fetching payment status: {e}")
        return {
            "total_amount": 0,
            "paid_amount": 0,
            "pending_amount": 0,
            "payments": []
        }

# ===== Application Tools =====

def get_application_status(db: Session, student_id: str):
    """Get application status"""
    try:
        applications = db.query(ApplicationModel).filter(
            ApplicationModel.student_id == student_id
        ).all()
        
        return [
            {
                "program": app.program.name if app.program else "Unknown",
                "program_code": app.program.code if app.program else None,
                "status": app.status,
                "applied_on": app.applied_on.isoformat(),
                "updated": app.updated_at.isoformat()
            }
            for app in applications
        ]
    except Exception as e:
        logger.error(f"Error fetching application status: {e}")
        return []

# ===== Campus Info Tools =====

def get_campus_info(db: Session):
    """Get campus information"""
    try:
        important_dates = db.query(ImportantDateModel).order_by(
            ImportantDateModel.date
        ).limit(5).all()
        
        return {
            "campus_name": "Manipal Institute of Technology, Delhi NCR",
            "location": "Delhi, India",
            "established": 2008,
            "facilities": [
                "State-of-art laboratories",
                "Air-conditioned classrooms",
                "Well-stocked library",
                "Sports facilities",
                "Hostel accommodation",
                "Cafeteria",
                "Wi-Fi enabled campus"
            ],
            "upcoming_events": [
                {
                    "title": d.title,
                    "description": d.description,
                    "date": d.date.isoformat(),
                    "category": d.category
                }
                for d in important_dates
            ]
        }
    except Exception as e:
        logger.error(f"Error fetching campus info: {e}")
        return {}

# ===== FAQ Tools =====

def get_faqs(db: Session, language: str = "en"):
    """Get FAQs"""
    try:
        faqs = db.query(FAQModel).filter(
            FAQModel.language == language
        ).all()
        
        return [
            {
                "category": f.category,
                "question": f.question,
                "answer": f.answer
            }
            for f in faqs
        ]
    except Exception as e:
        logger.error(f"Error fetching FAQs: {e}")
        return []

# ===== Logging Tools =====

def log_agent_activity(
    db: Session,
    agent_type: str,
    intent: str,
    confidence: float,
    tools_called: list,
    input_text: str,
    output_text: str,
    conversation_id: str = None
):
    """Log agent activity"""
    try:
        from src.db.models import AgentLogModel
        
        log = AgentLogModel(
            conversation_id=conversation_id,
            agent_type=agent_type,
            intent=intent,
            confidence=confidence,
            tools_called=tools_called,
            input=input_text,
            output=output_text
        )
        db.add(log)
        db.commit()
        return log.id
    except Exception as e:
        logger.error(f"Error logging agent activity: {e}")
        return None

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from src.db.database import get_db
from src.db.models import ProspectiveStudentModel, ConversationModel, MessageModel
from src.types.schemas import ChatRequest, ChatResponse
from src.agents.orchestrator import AgentOrchestrator
from datetime import datetime
import uuid

router = APIRouter(prefix="/chat", tags=["chat"])
orchestrator = AgentOrchestrator()

@router.post("/messages", response_model=ChatResponse)
async def send_message(request: ChatRequest, db: Session = Depends(get_db)):
    """
    Send a message to the chatbot
    """
    try:
        # Get or create student
        if request.student_id:
            student = db.query(ProspectiveStudentModel).filter(
                ProspectiveStudentModel.student_id == request.student_id
            ).first()
            
            if not student:
                raise HTTPException(status_code=404, detail="Student not found")
        else:
            # Create anonymous student session
            student = ProspectiveStudentModel(
                name="Anonymous User",
                email=f"anonymous_{uuid.uuid4().hex[:8]}@temp.com",
                student_id=f"TEMP-{uuid.uuid4().hex[:8].upper()}",
                language_preference=request.language or "en"  # ✅ FIXED: was 'language'
            )
            db.add(student)
            db.commit()
            db.refresh(student)
        
        # Get or create conversation
        conversation = db.query(ConversationModel).filter(
            ConversationModel.student_id == student.student_id,
            ConversationModel.status == "active"
        ).first()
        
        if not conversation:
            conversation = ConversationModel(
                student_id=student.student_id,
                status="active"
            )
            db.add(conversation)
            db.commit()
            db.refresh(conversation)
        
        # Save user message
        user_message = MessageModel(
            conversation_id=conversation.id,
            role="user",
            content=request.message,
            timestamp=datetime.utcnow()
        )
        db.add(user_message)
        
        # Process message through orchestrator
        response_text = await orchestrator.process_message(
            message=request.message,
            student_id=student.student_id,
            language=request.language or student.language_preference,
            db=db
        )
        
        # Save assistant message
        assistant_message = MessageModel(
            conversation_id=conversation.id,
            role="assistant",
            content=response_text,
            timestamp=datetime.utcnow()
        )
        db.add(assistant_message)
        
        # Update conversation timestamp
        conversation.last_message_at = datetime.utcnow()
        
        db.commit()
        
        return ChatResponse(
            message=response_text,
            conversation_id=conversation.id,
            student_id=student.student_id
        )
        
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=str(e))

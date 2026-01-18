from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
import os
import logging
from contextlib import asynccontextmanager
import uuid
from datetime import datetime

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Import database
from src.db.database import SessionLocal, init_db

# ==================
# PYDANTIC MODELS
# ==================
class ChatRequest(BaseModel):
    message: str
    conversation_id: Optional[str] = None
    language: str = 'en'

class ChatResponse(BaseModel):
    response: str
    conversation_id: str
    language: str
    intent: Optional[str] = None
    agent_type: Optional[str] = None

# ==================
# LIFESPAN
# ==================
@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("🚀 Starting application...")
    try:
        init_db()
        logger.info("✅ Database initialized")
    except Exception as e:
        logger.error(f"❌ Database initialization failed: {e}")
    yield
    logger.info("🛑 Shutting down application...")

# ==================
# FASTAPI APP
# ==================
app = FastAPI(
    title="Swades University Enrollment API",
    description="AI-powered University Admission Assistant with Groq",
    version="2.0.0",
    lifespan=lifespan
)

# ==================
# CORS MIDDLEWARE
# ==================
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ==================
# MOUNT FRONTEND
# ==================
frontend_path = os.path.join(os.path.dirname(__file__), '..', 'frontend')
if os.path.exists(frontend_path):
    app.mount("/frontend", StaticFiles(directory=frontend_path, html=True), name="frontend")
    logger.info(f"✅ Frontend mounted from {frontend_path}")
else:
    logger.warning(f"⚠️  Frontend path not found: {frontend_path}")

# ==================
# HELPER FUNCTIONS
# ==================

def detect_intent(message: str):
    """Simple intent detection based on keywords"""
    message_lower = message.lower()
    
    if any(word in message_lower for word in ['program', 'course', 'degree', 'study', 'available', 'offered', 'btech', 'mba', 'msc', 'computer', 'mechanical', 'electronics']):
        return 'programs', 0.9
    elif any(word in message_lower for word in ['fee', 'cost', 'price', 'tuition', 'expensive', 'cheap', 'scholarship', 'payment', 'emi']):
        return 'fees', 0.9
    elif any(word in message_lower for word in ['apply', 'application', 'admission', 'enroll', 'join', 'register', 'how to']):
        return 'application', 0.85
    elif any(word in message_lower for word in ['eligibility', 'eligible', 'requirement', 'criteria', 'qualify', 'marks', 'percentage']):
        return 'eligibility', 0.85
    elif any(word in message_lower for word in ['date', 'deadline', 'when', 'schedule', 'timeline', 'calendar']):
        return 'dates', 0.85
    elif any(word in message_lower for word in ['hello', 'hi', 'hey', 'good morning', 'good evening']):
        return 'general', 0.95
    else:
        return 'general', 0.5

# ==================
# API ENDPOINTS
# ==================

@app.get("/")
async def root():
    """Root endpoint - API status"""
    return {
        "message": "Swades University Enrollment API",
        "status": "active",
        "version": "2.0.0 (Groq AI Powered)",
        "docs": "/docs"
    }

@app.get("/health")
async def health():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "database": "connected",
        "ai": "groq_enabled",
        "timestamp": datetime.now().isoformat()
    }

@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """
    Main chat endpoint - powered by Groq AI! 🤖
    
    Flow:
    1. Detect intent from user message
    2. Get relevant context from knowledge base
    3. Generate intelligent response using Groq AI
    4. Return contextual, natural language response
    """
    try:
        logger.info(f"📥 Message: {request.message[:50]}...")
        
        # Create conversation ID if new
        if not request.conversation_id:
            request.conversation_id = str(uuid.uuid4())
            logger.info(f"🆕 New conversation: {request.conversation_id}")
        
        # Step 1: Detect intent
        intent, confidence = detect_intent(request.message)
        logger.info(f"📍 Intent detected: {intent} (confidence: {confidence:.0%})")
        
        # Step 2: Import Groq agent
        from src.agents.groq_agent import generate_response_with_groq, get_context_for_intent
        
        # Step 3: Get context for intent
        context = get_context_for_intent(intent)
        logger.info(f"📚 Context retrieved for: {intent}")
        
        # Step 4: Generate AI response with Groq
        logger.info(f"🤖 Calling Groq AI...")
        response_text = generate_response_with_groq(
            user_message=request.message,
            intent=intent,
            context=context,
            language=request.language
        )
        
        logger.info(f"✅ AI response generated successfully")
        
        return ChatResponse(
            response=response_text,
            conversation_id=request.conversation_id,
            language=request.language,
            intent=intent,
            agent_type="groq_llama_3.1"
        )
        
    except Exception as e:
        logger.error(f"❌ Error in chat endpoint: {str(e)}", exc_info=True)
        raise HTTPException(status_code=500, detail=f"Error: {str(e)}")

@app.get("/programs")
async def get_programs():
    """Get all available programs"""
    return {
        "programs": [
            {
                "name": "B.Tech Computer Science",
                "code": "BCS-001",
                "duration": "4 years",
                "fees": "₹5.5L/year",
                "seats": "120 (45 available)"
            },
            {
                "name": "B.Tech Electronics & Communication",
                "code": "BEC-002",
                "duration": "4 years",
                "fees": "₹5L/year",
                "seats": "100 (30 available)"
            },
            {
                "name": "B.Tech Mechanical Engineering",
                "code": "BME-003",
                "duration": "4 years",
                "fees": "₹4.8L/year",
                "seats": "90 (20 available)"
            },
            {
                "name": "B.Tech Data Science",
                "code": "BDS-004",
                "duration": "4 years",
                "fees": "₹6L/year",
                "seats": "60 (15 available)"
            },
            {
                "name": "B.B.A Business Administration",
                "code": "BBA-005",
                "duration": "3 years",
                "fees": "₹3L/year",
                "seats": "150 (60 available)"
            },
        ]
    }

@app.get("/important-dates")
async def get_important_dates():
    """Get important admission dates"""
    return {
        "dates": [
            {"event": "Application Start", "date": "2026-03-01"},
            {"event": "Application Deadline", "date": "2026-05-31"},
            {"event": "Entrance Exam", "date": "2026-06-15"},
            {"event": "Result Announcement", "date": "2026-07-01"},
            {"event": "Counseling", "date": "2026-07-10"},
            {"event": "Session Begins", "date": "2026-08-15"},
        ]
    }

# ==================
# RUN SERVER
# ==================
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "src.main:app",
        host="127.0.0.1",
        port=8000,
        reload=True,
        log_level="info"
    )

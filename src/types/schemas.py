from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List, Dict, Any
from datetime import datetime
from enum import Enum

# Enums
class LanguageEnum(str, Enum):
    en = "en"
    hi = "hi"
    te = "te"
    ta = "ta"
    bn = "bn"

class AgentType(str, Enum):
    intent = "intent"
    information = "information"
    application = "application"
    language = "language"
    orchestrator = "orchestrator"

class IntentType(str, Enum):
    program_inquiry = "program_inquiry"
    eligibility_check = "eligibility_check"
    fee_inquiry = "fee_inquiry"
    application_status = "application_status"
    admission_process = "admission_process"
    important_dates = "important_dates"
    general_query = "general_query"

class AgentCapability(BaseModel):
    agent_type: AgentType
    name: str
    description: str
    capabilities: List[str]

# Router/Agent Schemas
class StudentContext(BaseModel):
    student_id: Optional[str] = None
    language: str = "en"
    conversation_history: List[Dict[str, Any]] = []
    current_intent: Optional[str] = None

class RouterDecision(BaseModel):
    agent_type: AgentType
    intent: IntentType
    confidence: float
    language: str

# Chat Schemas
class ChatRequest(BaseModel):
    message: str
    student_id: Optional[str] = None
    language: Optional[str] = "en"

class ChatResponse(BaseModel):
    message: str
    conversation_id: str
    student_id: str

class Message(BaseModel):
    role: str
    content: str
    timestamp: Optional[datetime] = None

# Student Schemas
class ProspectiveStudentBase(BaseModel):
    name: str
    email: EmailStr
    phone: Optional[str] = None
    date_of_birth: Optional[datetime] = None
    address: Optional[str] = None
    language_preference: Optional[str] = "en"

class ProspectiveStudentCreate(ProspectiveStudentBase):
    student_id: str

class ProspectiveStudentResponse(ProspectiveStudentBase):
    id: str
    student_id: str
    created_at: datetime
    
    class Config:
        from_attributes = True

# Qualification Schemas
class QualificationCreate(BaseModel):
    student_id: str
    exam_name: str
    board_university: Optional[str] = None
    year: Optional[int] = None
    percentage: Optional[float] = None
    cgpa: Optional[float] = None

class QualificationResponse(BaseModel):
    id: str
    student_id: str
    exam_name: str
    percentage: Optional[float] = None
    cgpa: Optional[float] = None
    
    class Config:
        from_attributes = True

# Program Schemas
class ProgramBase(BaseModel):
    name: str
    code: str
    description: Optional[str] = None
    duration: Optional[int] = None
    category: Optional[str] = None
    total_seats: Optional[int] = None
    seats_available: Optional[int] = None
    cutoff_score: Optional[float] = None
    min_percentage: Optional[float] = None
    annual_fees: Optional[float] = None

class ProgramResponse(ProgramBase):
    id: str
    created_at: datetime
    
    class Config:
        from_attributes = True

# Application Schemas
class ApplicationCreate(BaseModel):
    student_id: str
    program_id: str
    documents_submitted: Optional[dict] = None

class ApplicationResponse(BaseModel):
    id: str
    student_id: str
    program_id: str
    status: str
    application_date: datetime
    
    class Config:
        from_attributes = True

# FAQ Schemas
class FAQResponse(BaseModel):
    id: str
    question: str
    answer: str
    category: Optional[str] = None
    language: str
    
    class Config:
        from_attributes = True

# Important Date Schemas
class ImportantDateResponse(BaseModel):
    id: str
    event_name: str
    event_date: datetime
    description: Optional[str] = None
    category: Optional[str] = None
    
    class Config:
        from_attributes = True

# Agent Log Schemas
class AgentLogCreate(BaseModel):
    agent_type: AgentType
    action: str
    student_id: Optional[str] = None
    intent: Optional[str] = None
    success: bool = True
    error_message: Optional[str] = None
    execution_time: Optional[float] = None

class AgentLogResponse(BaseModel):
    id: str
    agent_type: str
    action: str
    success: bool
    timestamp: datetime
    
    class Config:
        from_attributes = True

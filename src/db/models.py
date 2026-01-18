# COMPLETE src/db/models.py - COPY ALL OF THIS

from sqlalchemy import Column, String, Integer, DateTime, Float, JSON, ForeignKey, Text, Boolean
from sqlalchemy.orm import declarative_base, relationship
from datetime import datetime
import uuid

Base = declarative_base()

class ProspectiveStudentModel(Base):
    __tablename__ = "prospective_students"
    
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    name = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)
    phone = Column(String)
    date_of_birth = Column(DateTime)
    address = Column(Text)
    student_id = Column(String, unique=True, nullable=False)
    language_preference = Column(String, default="en")
    created_at = Column(DateTime, default=datetime.utcnow)
    
    qualifications = relationship("QualificationModel", back_populates="student")
    applications = relationship("ApplicationModel", back_populates="student")
    conversations = relationship("ConversationModel", back_populates="student")

class QualificationModel(Base):
    __tablename__ = "qualifications"
    
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    student_id = Column(String, ForeignKey("prospective_students.student_id"), nullable=False)
    exam_name = Column(String)
    board_university = Column(String)
    year = Column(Integer)
    percentage = Column(Float)
    cgpa = Column(Float)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    student = relationship("ProspectiveStudentModel", back_populates="qualifications")

class ProgramModel(Base):
    __tablename__ = "programs"
    
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    name = Column(String, nullable=False)
    code = Column(String, unique=True, nullable=False)
    description = Column(Text)
    duration = Column(Integer)
    category = Column(String)
    total_seats = Column(Integer)
    seats_available = Column(Integer)
    cutoff_score = Column(Float)
    min_percentage = Column(Float)
    annual_fees = Column(Float)
    specializations = Column(JSON)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    eligibility_criteria = relationship("EligibilityCriteriaModel", back_populates="program")
    applications = relationship("ApplicationModel", back_populates="program")

class EligibilityCriteriaModel(Base):
    __tablename__ = "eligibility_criteria"
    
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    program_id = Column(String, ForeignKey("programs.id"), nullable=False)
    criteria_type = Column(String)
    min_score = Column(Float)
    required_subjects = Column(JSON)
    age_limit = Column(Integer)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    program = relationship("ProgramModel", back_populates="eligibility_criteria")

class ApplicationModel(Base):
    __tablename__ = "applications"
    
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    student_id = Column(String, ForeignKey("prospective_students.student_id"), nullable=False)
    program_id = Column(String, ForeignKey("programs.id"), nullable=False)
    status = Column(String, default="pending")
    application_date = Column(DateTime, default=datetime.utcnow)
    documents_submitted = Column(JSON)
    remarks = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    student = relationship("ProspectiveStudentModel", back_populates="applications")
    program = relationship("ProgramModel", back_populates="applications")
    payments = relationship("PaymentModel", back_populates="application")

class PaymentModel(Base):
    __tablename__ = "payments"
    
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    application_id = Column(String, ForeignKey("applications.id"), nullable=False)
    amount = Column(Float, nullable=False)
    payment_type = Column(String)
    status = Column(String, default="pending")
    transaction_id = Column(String)
    payment_date = Column(DateTime)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    application = relationship("ApplicationModel", back_populates="payments")

class ConversationModel(Base):
    __tablename__ = "conversations"
    
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    student_id = Column(String, ForeignKey("prospective_students.student_id"), nullable=False)
    started_at = Column(DateTime, default=datetime.utcnow)
    last_message_at = Column(DateTime, default=datetime.utcnow)
    status = Column(String, default="active")
    
    student = relationship("ProspectiveStudentModel", back_populates="conversations")
    messages = relationship("MessageModel", back_populates="conversation")

class MessageModel(Base):
    __tablename__ = "messages"
    
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    conversation_id = Column(String, ForeignKey("conversations.id"), nullable=False)
    role = Column(String, nullable=False)
    content = Column(Text, nullable=False)
    agent_type = Column(String)
    intent = Column(String)
    timestamp = Column(DateTime, default=datetime.utcnow)
    
    conversation = relationship("ConversationModel", back_populates="messages")

class ImportantDateModel(Base):
    __tablename__ = "important_dates"
    
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    event_name = Column(String, nullable=False)
    event_date = Column(DateTime, nullable=False)
    description = Column(Text)
    category = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)

class FAQModel(Base):
    __tablename__ = "faqs"
    
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    question = Column(Text, nullable=False)
    answer = Column(Text, nullable=False)
    category = Column(String)
    language = Column(String, default="en")
    created_at = Column(DateTime, default=datetime.utcnow)

class EnquiryModel(Base):
    __tablename__ = "enquiries"
    
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    student_id = Column(String, nullable=False)
    subject = Column(String, nullable=False)
    message = Column(Text, nullable=False)
    status = Column(String, default="open")
    response = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)
    resolved_at = Column(DateTime)

class AgentLogModel(Base):
    __tablename__ = "agent_logs"
    
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    agent_type = Column(String, nullable=False)
    action = Column(String, nullable=False)
    student_id = Column(String)
    intent = Column(String)
    success = Column(Boolean, default=True)
    error_message = Column(Text)
    execution_time = Column(Float)
    timestamp = Column(DateTime, default=datetime.utcnow)

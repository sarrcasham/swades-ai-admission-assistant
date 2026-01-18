# Complete data/seed_data.py - WITH DUPLICATE CHECK

from src.db.models import (
    ProgramModel, EligibilityCriteriaModel, ProspectiveStudentModel,
    QualificationModel, ImportantDateModel, FAQModel
)
from datetime import datetime, timedelta
import json

def seed_database(db):
    print("🌱 Seeding database...")
    
    # CHECK IF ALREADY SEEDED
    existing_programs = db.query(ProgramModel).count()
    if existing_programs > 0:
        print(f"⚠️  Database already has {existing_programs} programs. Skipping seed.")
        return
    
    # 1. Create Programs
    programs_data = [
        {
            "name": "B.Tech Computer Science and Engineering",
            "code": "BCS-001",
            "description": "4-year undergraduate program focused on software development, algorithms, and systems design",
            "duration": 4,
            "category": "Engineering",
            "total_seats": 120,
            "seats_available": 45,
            "cutoff_score": 250,
            "min_percentage": 85.0,
            "annual_fees": 550000,
            "specializations": json.dumps(["Artificial Intelligence", "Data Science", "Cloud Computing"])
        },
        {
            "name": "B.Tech Electronics and Communication",
            "code": "BEC-002",
            "description": "4-year program in electronics, signal processing, and telecommunications",
            "duration": 4,
            "category": "Engineering",
            "total_seats": 100,
            "seats_available": 30,
            "cutoff_score": 240,
            "min_percentage": 80.0,
            "annual_fees": 500000,
            "specializations": json.dumps(["5G Networks", "IoT", "Signal Processing"])
        },
        {
            "name": "B.Tech Mechanical Engineering",
            "code": "BME-003",
            "description": "4-year program in mechanical design, thermodynamics, and manufacturing",
            "duration": 4,
            "category": "Engineering",
            "total_seats": 90,
            "seats_available": 20,
            "cutoff_score": 235,
            "min_percentage": 78.0,
            "annual_fees": 480000,
            "specializations": json.dumps(["Robotics", "Automation", "Renewable Energy"])
        },
        {
            "name": "B.Tech Data Science",
            "code": "BDS-004",
            "description": "4-year program focused on machine learning, big data, and analytics",
            "duration": 4,
            "category": "Engineering",
            "total_seats": 60,
            "seats_available": 15,
            "cutoff_score": 260,
            "min_percentage": 90.0,
            "annual_fees": 600000,
            "specializations": json.dumps(["Machine Learning", "Data Engineering", "NLP"])
        },
        {
            "name": "B.B.A Business Administration",
            "code": "BBA-005",
            "description": "3-year program in business management, finance, and entrepreneurship",
            "duration": 3,
            "category": "Management",
            "total_seats": 150,
            "seats_available": 60,
            "cutoff_score": 0,
            "min_percentage": 50.0,
            "annual_fees": 300000,
            "specializations": json.dumps(["Finance", "Marketing", "Entrepreneurship"])
        }
    ]
    
    programs = []
    for prog_data in programs_data:
        program = ProgramModel(**prog_data)
        db.add(program)
        programs.append(program)
    
    db.commit()
    print("✅ Created 5 programs")
    
    # 2. Create Eligibility Criteria
    eligibility_data = [
        {"program_idx": 0, "min_percentage": 85.0, "subjects": ["Mathematics", "Physics", "Chemistry"]},
        {"program_idx": 1, "min_percentage": 80.0, "subjects": ["Mathematics", "Physics", "Chemistry"]},
        {"program_idx": 2, "min_percentage": 78.0, "subjects": ["Mathematics", "Physics", "Chemistry"]},
        {"program_idx": 3, "min_percentage": 90.0, "subjects": ["Mathematics", "Statistics", "Computer Science"]},
        {"program_idx": 4, "min_percentage": 50.0, "subjects": ["Any Stream"]}
    ]
    
    for criteria in eligibility_data:
        program = programs[criteria["program_idx"]]
        eligibility = EligibilityCriteriaModel(
            program_id=program.id,
            criteria_type="academic",
            min_score=criteria["min_percentage"],
            required_subjects=json.dumps(criteria["subjects"]),
            age_limit=25
        )
        db.add(eligibility)
    
    db.commit()
    print("✅ Created eligibility criteria")
    
    # 3. Create Students
    students_data = [
        {
            "name": "Rahul Sharma",
            "email": "rahul.sharma@example.com",
            "phone": "+91-9876543210",
            "student_id": "STUDENT-001",
            "language_preference": "en",
            "date_of_birth": datetime(2005, 3, 15)
        },
        {
            "name": "Priya Patel",
            "email": "priya.patel@example.com",
            "phone": "+91-9876543211",
            "student_id": "STUDENT-002",
            "language_preference": "hi",
            "date_of_birth": datetime(2005, 7, 22)
        },
        {
            "name": "Amit Kumar",
            "email": "amit.kumar@example.com",
            "phone": "+91-9876543212",
            "student_id": "STUDENT-003",
            "language_preference": "en",
            "date_of_birth": datetime(2005, 11, 8)
        },
        {
            "name": "Sneha Reddy",
            "email": "sneha.reddy@example.com",
            "phone": "+91-9876543213",
            "student_id": "STUDENT-004",
            "language_preference": "te",
            "date_of_birth": datetime(2005, 5, 19)
        },
        {
            "name": "Vikram Singh",
            "email": "vikram.singh@example.com",
            "phone": "+91-9876543214",
            "student_id": "STUDENT-005",
            "language_preference": "en",
            "date_of_birth": datetime(2005, 9, 30)
        }
    ]
    
    students = []
    for student_data in students_data:
        student = ProspectiveStudentModel(**student_data)
        db.add(student)
        students.append(student)
    
    db.commit()
    print("✅ Created 5 students")
    
    # 4. Create Qualifications
    qualifications_data = [
        {"student_idx": 0, "exam": "12th Board", "board": "CBSE", "year": 2023, "percentage": 92.5},
        {"student_idx": 1, "exam": "12th Board", "board": "CBSE", "year": 2023, "percentage": 88.0},
        {"student_idx": 2, "exam": "12th Board", "board": "State Board", "year": 2023, "percentage": 85.5},
        {"student_idx": 3, "exam": "12th Board", "board": "CBSE", "year": 2023, "percentage": 95.0},
        {"student_idx": 4, "exam": "12th Board", "board": "ICSE", "year": 2023, "percentage": 78.0}
    ]
    
    for qual_data in qualifications_data:
        student = students[qual_data["student_idx"]]
        qualification = QualificationModel(
            student_id=student.student_id,
            exam_name=qual_data["exam"],
            board_university=qual_data["board"],
            year=qual_data["year"],
            percentage=qual_data["percentage"]
        )
        db.add(qualification)
    
    db.commit()
    print("✅ Created qualifications")
    
    # 5. Create Important Dates
    today = datetime.now()
    dates_data = [
        {"name": "Application Start Date", "date": today + timedelta(days=10), "category": "Admission"},
        {"name": "Application End Date", "date": today + timedelta(days=60), "category": "Admission"},
        {"name": "Entrance Exam Date", "date": today + timedelta(days=75), "category": "Examination"},
        {"name": "Results Declaration", "date": today + timedelta(days=90), "category": "Results"},
        {"name": "Counseling Start", "date": today + timedelta(days=100), "category": "Counseling"}
    ]
    
    for date_data in dates_data:
        important_date = ImportantDateModel(
            event_name=date_data["name"],
            event_date=date_data["date"],
            category=date_data["category"],
            description=f"{date_data['name']} for academic year 2026-27"
        )
        db.add(important_date)
    
    db.commit()
    print("✅ Created important dates")
    
    # 6. Create FAQs
    faqs_data = [
        {
            "question": "What is the admission process?",
            "answer": "The admission process involves filling the online application form, appearing for the entrance exam, and participating in counseling based on merit.",
            "category": "Admission",
            "language": "en"
        },
        {
            "question": "What are the eligibility criteria?",
            "answer": "Eligibility varies by program. Generally, you need 50-90% in 12th grade with relevant subjects like Math, Physics, and Chemistry for engineering programs.",
            "category": "Eligibility",
            "language": "en"
        },
        {
            "question": "How much are the fees?",
            "answer": "Fees range from ₹3,00,000 to ₹6,00,000 per year depending on the program. Scholarships are available for meritorious students.",
            "category": "Fees",
            "language": "en"
        },
        {
            "question": "प्रवेश प्रक्रिया क्या है?",
            "answer": "प्रवेश प्रक्रिया में ऑनलाइन आवेदन पत्र भरना, प्रवेश परीक्षा में शामिल होना और योग्यता के आधार पर काउंसलिंग में भाग लेना शामिल है।",
            "category": "Admission",
            "language": "hi"
        },
        {
            "question": "What is the hostel facility?",
            "answer": "We provide separate hostel facilities for boys and girls with modern amenities, mess facilities, and 24/7 security.",
            "category": "Facilities",
            "language": "en"
        }
    ]
    
    for faq_data in faqs_data:
        faq = FAQModel(**faq_data)
        db.add(faq)
    
    db.commit()
    print("✅ Created FAQs")
    
    print("✨ Database seeding completed!")



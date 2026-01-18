from groq import Groq
import logging
from typing import Optional

logger = logging.getLogger(__name__)

# Your Groq API Key
GROQ_API_KEY = "YOUR_GROQ_API_KEY_HERE"

# Initialize Groq client
client = None
try:
    client = Groq(api_key=GROQ_API_KEY)
    logger.info("✅ Groq client initialized successfully")
except Exception as e:
    logger.error(f"❌ Groq initialization failed: {e}")

def generate_response_with_groq(
    user_message: str,
    intent: str,
    context: str,
    language: str = 'en'
) -> str:
    """
    Generate intelligent response using Groq AI
    """
    
    # Check if client is initialized
    if not client:
        logger.error("❌ Groq client not initialized!")
        return "Sorry, AI service is currently unavailable. Please try again later."
    
    # Language mapping
    lang_map = {
        'en': 'English',
        'hi': 'Hindi',
        'te': 'Telugu',
        'ta': 'Tamil',
        'bn': 'Bengali'
    }
    language_name = lang_map.get(language, 'English')
    
    # Build system prompt
    system_prompt = f"""You are a helpful and friendly university admission assistant for Swades University in India.

Your personality:
- Warm, professional, and encouraging
- Use emojis naturally (but not excessively)
- Keep responses clear and organized
- Be conversational but informative
- Respond in {language_name} language

Context about the question:
Intent: {intent}
Knowledge Base:
{context}

Instructions:
- Answer based on the provided context
- If asking about programs: List with key details (fees, duration, specializations)
- If asking about fees: Include payment options and scholarships
- If asking about eligibility: Be specific about requirements
- If asking about application: Give step-by-step guidance
- If asking about dates: Provide the timeline clearly
- If it's a greeting: Welcome them warmly and offer help
- Keep responses under 200 words
- Format with bullet points or numbering when listing items
- End with a helpful follow-up question when appropriate

IMPORTANT: Base your answer ONLY on the provided context. Do not make up information."""

    # Build messages
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_message}
    ]
    
    try:
        logger.info(f"🤖 Sending to Groq: Intent={intent}, Language={language_name}")
        logger.info(f"   Message preview: {user_message[:50]}...")
        
        # Call Groq API
        chat_completion = client.chat.completions.create(
            messages=messages,
            model="llama-3.3-70b-versatile",
            temperature=0.7,
            max_tokens=400,
            top_p=0.95,
        )
        
        response = chat_completion.choices[0].message.content
        logger.info(f"✅ Groq responded successfully ({len(response)} chars)")
        logger.info(f"   Response preview: {response[:100]}...")
        
        return response
        
    except Exception as e:
        logger.error(f"❌ Groq API Error: {type(e).__name__}: {str(e)}")
        logger.error(f"   Full error details:", exc_info=True)
        
        # Better fallback responses
        fallback_responses = {
            'programs': """🎓 **Available Programs:**

We offer 5 main programs:
• B.Tech Computer Science - 4 years, ₹5.5L/year
• B.Tech Electronics - 4 years, ₹5L/year  
• B.Tech Mechanical - 4 years, ₹4.8L/year
• B.Tech Data Science - 4 years, ₹6L/year
• B.B.A Business Admin - 3 years, ₹3L/year

Would you like details about any specific program?""",
            
            'fees': """💰 **Fee Information:**

Annual Fees Range: ₹3L - ₹6L depending on program
Application Fee: ₹1,000
Admission Fee: ₹10,000

Scholarships available:
• Merit-based: Up to 100% tuition
• Need-based: Up to 50%

Would you like payment plan details?""",
            
            'eligibility': """✅ **Basic Eligibility:**

For B.Tech:
• 12th pass with PCM
• Minimum 75% marks
• JEE Main score required
• Age: 17-25 years

For B.B.A:
• 12th pass (any stream)
• Minimum 50% marks
• No entrance exam

Need specific program requirements?""",
            
            'application': """📝 **How to Apply:**

1. Visit admissions.swades.edu
2. Register and fill form
3. Upload documents (10th/12th, ID proof)
4. Pay ₹1,000 application fee
5. Take entrance exam (if required)
6. Attend counseling

Applications open: March 1, 2026

Need help with any step?""",
            
            'dates': """📅 **Important Dates 2026:**

• Application: March 1 - May 31
• Entrance Exam: June 15
• Results: July 1
• Counseling: July 10-25
• Admission: July 26 - Aug 10
• Classes Begin: August 15

Mark your calendar! 📆""",
            
            'general': """👋 Welcome to Swades University!

I can help you with:
📚 Programs & Courses
💰 Fees & Scholarships
✅ Eligibility Criteria
📝 Application Process
📅 Important Dates

What would you like to know?"""
        }
        
        return fallback_responses.get(intent, fallback_responses['general'])


def get_context_for_intent(intent: str) -> str:
    """Get relevant context based on intent"""
    
    context_db = {
        'programs': """
Available Programs at Swades University:

1. B.Tech Computer Science and Engineering
   - Duration: 4 years (8 semesters)
   - Annual Fees: ₹5,50,000
   - Total Seats: 120 (45 currently available)
   - JEE Main Cutoff: 250/360
   - Minimum 12th Marks: 85% in PCM
   - Specializations: AI, Data Science, Cloud Computing
   - Placement Rate: 98%, Average Package: ₹8.5 LPA

2. B.Tech Electronics and Communication
   - Duration: 4 years
   - Annual Fees: ₹5,00,000
   - Total Seats: 100 (30 available)
   - JEE Main Cutoff: 240/360
   - Minimum 12th: 80% in PCM
   - Specializations: 5G Networks, IoT, Signal Processing
   - Placement Rate: 95%, Average Package: ₹7 LPA

3. B.Tech Mechanical Engineering
   - Duration: 4 years
   - Annual Fees: ₹4,80,000
   - Total Seats: 90 (20 available)
   - JEE Main Cutoff: 235/360
   - Minimum 12th: 78% in PCM
   - Specializations: Robotics, Automation, Renewable Energy
   - Placement Rate: 92%, Average Package: ₹6.5 LPA

4. B.Tech Data Science
   - Duration: 4 years
   - Annual Fees: ₹6,00,000
   - Total Seats: 60 (15 available)
   - JEE Main Cutoff: 260/360 (Highest)
   - Minimum 12th: 90% in PCM + Maths
   - Specializations: ML, Data Engineering, NLP
   - Placement Rate: 100%, Average Package: ₹10 LPA

5. B.B.A Business Administration
   - Duration: 3 years (6 semesters)
   - Annual Fees: ₹3,00,000
   - Total Seats: 150 (60 available)
   - No entrance exam (Merit-based)
   - Minimum 12th: 50% (any stream)
   - Specializations: Finance, Marketing, Entrepreneurship
   - Placement Rate: 88%, Average Package: ₹5 LPA
""",
        'fees': """
Complete Fee Structure:

B.Tech Programs:
- Computer Science: ₹5,50,000/year × 4 years = ₹22 lakhs total
- Electronics: ₹5,00,000/year × 4 years = ₹20 lakhs total
- Mechanical: ₹4,80,000/year × 4 years = ₹19.2 lakhs total
- Data Science: ₹6,00,000/year × 4 years = ₹24 lakhs total

Management:
- B.B.A: ₹3,00,000/year × 3 years = ₹9 lakhs total
- MBA: ₹4,00,000/year × 2 years = ₹8 lakhs total

One-time Fees:
- Application Fee: ₹1,000 (non-refundable)
- Admission Fee: ₹10,000 (one-time, refundable on graduation)
- Caution Deposit: ₹5,000 (refundable)

Optional (Hostel):
- Hostel Fee: ₹80,000/year (AC rooms available at ₹1,20,000)
- Mess Fee: ₹50,000/year (3 meals/day)

Scholarships:
1. Merit Scholarship: 100% tuition for JEE toppers (Rank < 5000)
2. Merit Scholarship: 50% tuition for JEE Rank 5000-10000
3. Merit Scholarship: 25% tuition for JEE Rank 10000-20000
4. Need-based Aid: Up to 50% for family income < ₹5 LPA
5. Sports Scholarship: ₹1 lakh/year for national level athletes
6. Girl Child: 10% fee concession for all female students
7. SC/ST: Government scholarships applicable
8. Defense Quota: 20% concession for defense personnel children

Payment Options:
- One-time full payment: 2% discount
- Semester-wise: No extra charge (pay every 6 months)
- EMI: Available through HDFC, ICICI, SBI (6-12 months, 8-10% interest)
- Education Loan: Tie-ups with all major banks

Fee Refund Policy:
- Before July 31: 90% refund
- Aug 1-15: 50% refund
- After Aug 15: No refund
""",
        'eligibility': """
Detailed Eligibility Criteria:

B.Tech (CSE/ECE/Mechanical/Data Science):
Educational Qualification:
- 12th pass from recognized board
- Must have Physics, Chemistry, Mathematics (PCM)
- Minimum aggregate: 75% in PCM (70% for SC/ST/OBC)
- Each subject minimum: 60% in Physics, Chemistry, Maths individually

Entrance Exam:
- JEE Main score mandatory
- OR Swades University Entrance Test (if no JEE)
- Cutoff varies: CSE=250, Data Science=260, ECE=240, Mech=235 (out of 360)

Age Criteria:
- Minimum: 17 years as of Dec 31, 2026
- Maximum: 25 years (relaxation of 5 years for SC/ST)

Additional:
- Medical fitness certificate required
- Must not have any active backlogs in 12th

B.Tech Data Science (Additional):
- Mathematics must be scored 90%+ in 12th
- Strong background in Statistics/CS preferred

B.B.A Business Administration:
Educational:
- 12th pass from any stream (Science/Commerce/Arts)
- Minimum 50% aggregate (45% for SC/ST)
- English mandatory subject in 10th/12th

No Entrance Exam:
- Direct admission based on 12th marks
- Interview may be conducted

Age: 17-23 years

MBA Program:
- Bachelor's degree (any discipline) with 50% marks
- CAT/MAT/GMAT score required (CAT 50%ile minimum)
- 2+ years work experience preferred but not mandatory
- No upper age limit

M.Sc Programs:
- Bachelor's in relevant field (B.Sc for M.Sc)
- 60% aggregate in graduation
- Entrance test may be required

Special Categories:
- SC/ST: 5% marks relaxation + reserved seats
- OBC: 3% marks relaxation + reserved seats  
- PWD: Special consideration as per norms + 5% reserved seats
- NRI/Foreign: Separate quota (10% seats), fees 2x higher
- Kashmir Migrants: Special provisions
- Sports Quota: National/State level athletes (5% seats)

Documents Required:
- 10th & 12th Marksheets & Certificates
- JEE scorecard (for B.Tech)
- Aadhaar card
- Category certificate (if applicable)
- Passport-size photos
- Transfer certificate from previous school
- Character certificate
- Medical fitness certificate
""",
        'application': """
Complete Application Process:

STEP 1: Online Registration (10 minutes)
- Visit: https://admissions.swades.edu
- Click "New Registration"
- Enter email, mobile, create password
- Verify via OTP
- Login to dashboard

STEP 2: Fill Application Form (30 minutes)
Personal Details:
- Full name, date of birth, gender
- Father's/Mother's name and occupation
- Aadhaar number, contact details

Academic Details:
- 10th board, year, percentage, school
- 12th board, year, percentage, school
- JEE Main roll number and marks (if applicable)

Program Selection:
- Choose up to 3 program preferences in order
- Example: 1. B.Tech CSE, 2. B.Tech Data Science, 3. B.Tech ECE

Guardian Information:
- Parent/Guardian name, occupation, income
- Contact number, email

Address:
- Permanent address
- Communication address
- Pin code, state, district

STEP 3: Upload Documents (Scan as PDF, max 2MB each)
Required Documents:
□ 10th Marksheet
□ 10th Certificate
□ 12th Marksheet (or admit card if result pending)
□ 12th Certificate
□ JEE Main Scorecard (for B.Tech)
□ Aadhaar Card front & back
□ Recent passport-size photo (white background)
□ Signature on white paper

Optional (if applicable):
□ Category certificate (SC/ST/OBC)
□ Income certificate (for scholarship)
□ Sports certificate (for sports quota)
□ Disability certificate (for PWD)

STEP 4: Application Fee Payment
Amount: ₹1,000 (non-refundable)
Payment Methods:
- Credit/Debit Card (Visa, MasterCard, RuPay)
- Net Banking (all major banks)
- UPI (Google Pay, PhonePe, Paytm)
- Wallets (Paytm, MobiKwik)

Important: Save payment receipt! You'll need transaction ID.

STEP 5: Submit & Download
- Review all information carefully
- Click "Final Submit" (can't edit after this)
- Download application form PDF
- Note your Application Number
- You'll receive confirmation email & SMS

STEP 6: Entrance Exam (For B.Tech only)
If you have JEE Main score:
- Submit scorecard, no additional exam needed

If no JEE Main:
- Appear for Swades Entrance Exam
- Exam Date: June 15, 2026
- Admit Card: Download from portal on June 5
- Syllabus: Physics, Chemistry, Maths (12th level)
- Duration: 3 hours, 90 questions, 360 marks
- Pattern: MCQ based, 4 marks correct, -1 wrong
- Exam Centers: Delhi, Mumbai, Bangalore, Chennai, Hyderabad

STEP 7: Result & Merit List
- Results declared: July 1, 2026
- Check at: results.swades.edu
- Enter Application Number & DOB
- Download scorecard
- Merit list published online
- SMS/Email alert sent

STEP 8: Counseling (If Shortlisted)
Round 1: July 10-15, 2026
Round 2: July 16-20, 2026
Round 3 (Spot): July 21-25, 2026

Process:
- Online/Offline option available
- Bring original documents
- Document verification
- Program allocation based on rank & preference
- Choice filling (can change preferences)
- Seat allotment

STEP 9: Final Admission
- Receive admission letter (email + SMS)
- Pay admission fee: ₹10,000
- Pay first semester fee
- Submit original documents:
  * All marksheets & certificates
  * Transfer certificate from previous school
  * Character certificate
  * Medical fitness certificate
  * Migration certificate (if from different board)
- Complete medical check-up at campus
- Get student ID card
- Hostel allotment (if required)

STEP 10: Classes Begin
- Orientation: August 12-14, 2026
- Classes start: August 15, 2026
- Receive timetable, books, uniform details

Important Timeline Summary:
March 1: Applications open
May 31: Last date to apply
June 1-7: Late applications (₹500 extra)
June 15: Entrance exam
July 1: Results
July 10-25: Counseling
July 26-Aug 10: Final admission
August 15: Classes begin

Helpline:
- Phone: 1800-XXX-XXXX (9 AM - 6 PM, Mon-Sat)
- Email: admissions@swades.edu
- WhatsApp: +91-XXXXX-XXXXX
- Chat: Available on website

Pro Tips:
✓ Apply early, don't wait for deadline
✓ Keep scanned documents ready beforehand
✓ Double-check all information before submitting
✓ Save application number and password safely
✓ Check email/SMS regularly for updates
✓ Prepare well for entrance exam
✓ Attend counseling with original documents
""",
        'dates': """
Complete 2026 Admission Calendar:

=== APPLICATION PHASE ===
March 1, 2026 (Monday)
- Application portal opens at 9:00 AM
- Registration begins

March 1 - May 31, 2026
- Regular application period (3 months)
- No late fees

May 31, 2026 (Sunday) 11:59 PM
- Regular application deadline
- Portal closes temporarily

June 1-7, 2026
- Late application with ₹500 penalty
- Limited seats remaining

June 7, 2026 (Sunday) 11:59 PM
- Final deadline (no extensions)
- Payment gateway closes

=== EXAM PHASE ===
June 5, 2026 (Friday)
- Admit card download opens
- Exam center details available

June 15, 2026 (Monday)
- Swades Entrance Examination
- Timing: 10:00 AM - 1:00 PM (3 hours)
- Reporting time: 9:00 AM
- Centers: Delhi NCR, Mumbai, Bangalore, Hyderabad, Chennai, Pune

=== RESULT PHASE ===
July 1, 2026 (Wednesday)
- Result declaration at 12:00 PM
- Available at: results.swades.edu
- Scorecard download begins
- Merit list published
- SMS/Email alerts sent

July 1-5, 2026
- Score verification window (if needed)
- Queries: results@swades.edu

July 5, 2026
- Final merit list (after queries)
- Counseling schedule released

=== COUNSELING PHASE ===
July 8-9, 2026
- Pre-counseling orientation (online webinar)
- Document checklist shared

July 10-15, 2026 - ROUND 1
- First counseling round
- Online option available
- Document verification: 10 AM - 4 PM
- Choice filling deadline: July 15, 11:59 PM

July 16, 2026
- Round 1 seat allotment results
- Accept/Reject deadline: July 16, 5 PM

July 17-20, 2026 - ROUND 2
- Second counseling round
- For remaining seats
- Document verification
- Choice filling deadline: July 20, 11:59 PM

July 21, 2026
- Round 2 results
- Accept/Reject deadline: July 21, 5 PM

July 22-25, 2026 - ROUND 3 (SPOT)
- Walk-in spot counseling
- Last chance for admission
- On-spot seat allotment
- First-come-first-serve for remaining seats

=== ADMISSION PHASE ===
July 26 - August 10, 2026
- Final admission period (15 days)
- Fee payment window open

Payment Deadlines:
- Admission fee (₹10,000): Within 3 days of allotment
- First semester fee: Before August 10
- Late payment penalty: ₹1,000 after August 10

Document Submission:
- Original documents: July 26 - August 10
- Verification timings: 9 AM - 5 PM (Mon-Sat)
- Location: Admission Office, Main Campus

August 1-5, 2026
- Hostel allotment (for outstation students)
- Room keys distribution
- Hostel fees payment

August 5-10, 2026
- Medical check-up at campus hospital
- Student ID card issuance
- Library card issuance

=== ORIENTATION & CLASSES ===
August 12, 2026 (Wednesday)
- Fresher's orientation program
- Campus tour
- Department introduction
- Club & societies fair

August 13, 2026 (Thursday)
- Academic induction
- Faculty meet & greet
- Lab tour
- Timetable distribution

August 14, 2026 (Friday)
- Anti-ragging session
- Rules & regulations briefing
- Student handbook distribution
- IT systems training

August 15, 2026 (Saturday)
- ACADEMIC SESSION BEGINS
- First day of classes
- Attendance starts
- Book distribution

=== SEMESTER SCHEDULE ===
August 15 - December 15, 2026: Semester 1
October 15-25: Mid-term break (Diwali)
November 20-30: Mid-semester exams
December 20, 2026 - January 5, 2027: Winter break
January 6 - May 15, 2027: Semester 2
April: End-semester exams

=== SPECIAL DATES ===
Republic Day: January 26 (Holiday)
Independence Day: August 15 (Classes + Flag hoisting)
Diwali Break: October 15-25, 2026
Christmas: December 25 (Holiday)

=== HOLIDAYS ===
- Sundays: Weekly off
- National holidays: As per government calendar
- Festival holidays: Diwali, Holi, Eid, Christmas
- Mid-term break: 10 days
- Winter break: 15 days
- Summer break: 45 days (May-June)

=== CONTACT FOR DATE QUERIES ===
Phone: 1800-XXX-XXXX
Email: calendar@swades.edu
Website: www.swades.edu/academic-calendar

IMPORTANT NOTES:
⚠️ All dates are subject to change due to:
- Government directives
- COVID-19 situations
- Natural calamities
- Administrative decisions

✓ Changes will be notified via:
- Email to registered address
- SMS to registered mobile
- Website announcements
- Notice board

✓ Regularly check official website
✓ Keep notifications enabled
✓ Follow official social media for updates

REMINDER TIPS:
📱 Set calendar reminders for:
- Application deadline
- Exam date
- Result date
- Counseling rounds
- Fee payment deadlines
- Class commencement
""",
        'general': """
About Swades University - Complete Information:

=== OVERVIEW ===
Established: 1995
Location: Delhi NCR, Haryana, India
Campus Size: 200 acres
Type: Deemed University (UGC Approved)
Accreditation: NAAC A+ Grade (3.7/4.0)
NBA: All Engineering programs accredited
NIRF Ranking: Top 100 Engineering colleges in India

=== ACADEMIC PROGRAMS ===
We offer undergraduate, postgraduate, and doctoral programs across:

Engineering (5 B.Tech programs):
- Computer Science & Engineering
- Electronics & Communication
- Mechanical Engineering
- Data Science
- Civil Engineering

Management (3 programs):
- B.B.A (Bachelor of Business Administration)
- MBA (Master of Business Administration)
- Executive MBA (for working professionals)

Sciences (4 M.Sc programs):
- Computer Science
- Data Science & AI
- Mathematics
- Physics

Doctoral Programs:
- Ph.D. in Engineering, Management, Sciences

=== FACULTY ===
Total Faculty: 500+
- Professors: 100+
- Associate Professors: 150+
- Assistant Professors: 250+
- Ph.D. holders: 80%
- Industry experience: 60%
- International faculty: 20+
- Student-teacher ratio: 15:1

=== STUDENT STRENGTH ===
Total Students: 5,000+
- Undergraduate: 3,500
- Postgraduate: 1,200
- Doctoral: 300
- International students: 200+ (from 25 countries)
- Gender ratio: 40% female, 60% male

=== CAMPUS FACILITIES ===

Academic:
- 50+ Modern classrooms (AC, smart boards)
- 30+ Advanced laboratories
- Central library (50,000+ books, 200+ journals)
- Digital library with e-resources
- 24/7 computer labs with high-speed internet
- Auditorium (1,000 seating capacity)
- Seminar halls (10 halls, 100-200 capacity each)
- Innovation lab & startup incubation center

Residential:
- Boys hostel: 2,000 capacity
- Girls hostel: 1,000 capacity
- AC rooms available
- 24/7 security with CCTV
- Mess with multi-cuisine options
- Common rooms with TV, indoor games
- Wi-Fi enabled hostels
- Laundry facilities

Sports & Recreation:
- Football ground
- Cricket ground with nets
- Basketball courts (3)
- Tennis courts (2)
- Badminton courts (6 indoor)
- Volleyball court
- Athletics track (400m)
- Swimming pool (Olympic size)
- Gymnasium (modern equipment)
- Yoga center
- Indoor games room (TT, chess, carrom)

Medical & Wellness:
- 24/7 medical center with doctors
- Ambulance facility
- Tie-up with nearby hospitals
- Counseling center (mental health support)
- Pharmacy

Food & Shopping:
- Central cafeteria (3,000 capacity)
- 5+ food courts with variety
- Coffee shops (CCD, Café Coffee Day)
- Stationary shop
- Book store
- ATMs (SBI, HDFC, ICICI)
- Mini shopping complex

Other Facilities:
- Transport: Buses from Delhi, Gurgaon, Noida
- Guest house for parents
- Conference center
- Amphitheater for cultural events
- Botanical garden
- Power backup (24/7)
- Rainwater harvesting
- Solar panels (50% power from solar)

=== PLACEMENTS ===
Placement Statistics (2025):
- Placement Rate: 95% (highest in 5 years)
- Average Package: ₹7.5 LPA
- Highest Package: ₹45 LPA (Microsoft)
- Median Package: ₹6 LPA
- Companies visited: 150+

Top Recruiters:
IT/Software: Microsoft, Google, Amazon, Adobe, Oracle, TCS, Infosys, Wipro, Cognizant, Accenture
Core Engineering: L&T, Tata Motors, Mahindra, Bosch
Finance: KPMG, Deloitte, EY, PwC
Consulting: Bain, BCG, McKinsey (for MBA)
Startups: Swiggy, Zomato, Paytm, Ola, Flipkart

Placement Process:
- Pre-placement talks from companies
- Resume building workshops
- Mock interviews
- Aptitude training
- Soft skills development
- 6-month internship mandatory (before final year)

=== STUDENT CLUBS & ACTIVITIES ===
Technical Clubs (10+):
- Coding Club, Robotics Club, AI/ML Club
- Web Development Club, App Development Club
- Electronics & IoT Club, Mechanical Club

Cultural Clubs (15+):
- Music, Dance, Drama, Photography
- Fine Arts, Literary Society, Debate Club

Sports Clubs:
- All major sports have dedicated clubs
- Regular inter-college tournaments

Other Societies:
- Entrepreneurship Cell (E-Cell)
- Social Service Club (NSS, NCC)
- Environment Club
- Women Empowerment Cell
- International Students Association

Annual Events:
- Tech Fest (Technova): September
- Cultural Fest (Euphoria): February
- Sports Meet (Adrenaline): November
- Hackathons: Monthly
- Guest lectures by industry leaders

=== RESEARCH & INNOVATION ===
- 100+ research papers published annually
- 20+ patents filed
- 10+ ongoing research projects
- Collaborations with IITs, NITs, foreign universities
- Research grants: ₹5 Cr+ annually
- Startup incubation center (20+ startups incubated)
- Innovation lab with latest equipment

=== SCHOLARSHIPS & FINANCIAL AID ===
University Scholarships:
- Merit: Based on entrance exam rank
- Need-based: Based on family income
- Sports: For national/state level athletes
- Girl child: 10% fee concession

Government Scholarships:
- SC/ST scholarships
- OBC fee waiver
- Minority scholarships
- State government schemes

Private Scholarships:
- Various corporate scholarships
- Alumni scholarships

Education Loans:
- Tie-ups with 10+ banks
- Up to 100% loan amount
- Low interest rates (7-9%)
- Easy processing

=== INTERNATIONAL COLLABORATIONS ===
Partner Universities (20+):
- USA: UC Berkeley, Stanford (for research)
- UK: Oxford, Cambridge (student exchange)
- Germany: TU Munich
- Singapore: NUS, NTU
- Australia: University of Melbourne

Programs:
- Student exchange (1 semester abroad)
- Dual degree programs
- Internships abroad
- Faculty exchange
- Joint research projects

=== ADMISSION SUPPORT ===
How we help prospective students:

Before Admission:
- Campus tours (book at visit@swades.edu)
- Virtual tours on website
- Webinars about programs & campus life
- Chat support on website
- Admission counselors (toll-free helpline)
- College fairs & school visits

During Admission:
- Application assistance
- Document verification help
- Fee payment guidance
- Hostel booking
- Transport arrangement

After Admission:
- Orientation program
- Mentorship program (senior students assigned)
- Academic counseling
- Career guidance
- Mental health support

=== CONTACT INFORMATION ===
Main Office:
- Address: Swades University, Sector 45, Delhi-Haryana Border, Gurugram - 122018
- Phone: +91-124-XXXX-XXXX
- Toll-free: 1800-XXX-XXXX
- Email: info@swades.edu
- Website: www.swades.edu

Admissions:
- Email: admissions@swades.edu
- Phone: +91-XXXXX-XXXXX
- WhatsApp: +91-XXXXX-XXXXX (9 AM - 6 PM)
- Live chat: Available on website

Social Media:
- Facebook: facebook.com/swadesuniversity
- Instagram: @swadesuniversity
- Twitter: @swadesedu
- LinkedIn: Swades University Official
- YouTube: Swades University (campus tour videos)

Office Hours:
- Monday to Friday: 9:00 AM - 5:00 PM
- Saturday: 9:00 AM - 2:00 PM
- Sunday & holidays: Closed

=== WHY CHOOSE SWADES? ===
✓ 30 years of educational excellence
✓ World-class infrastructure
✓ Experienced faculty
✓ 95% placement record
✓ Beautiful green campus
✓ Safe & secure environment
✓ Affordable fees with scholarships
✓ Vibrant student life
✓ Strong alumni network (10,000+ globally)
✓ Industry connections
✓ Research opportunities
✓ International exposure
✓ Holistic development focus

=== ACCREDITATIONS & RANKINGS ===
- NAAC A+ Grade (2023)
- NBA Accredited (all engineering programs)
- UGC Approved Deemed University
- NIRF Rank: 85 (Engineering category)
- AICTE Approved
- ISO 9001:2015 Certified
- Green Campus Certified
- Member of AIU (Association of Indian Universities)

=== ALUMNI SUCCESS ===
Our alumni work at:
- Tech Giants: Google, Microsoft, Amazon, Apple, Facebook
- MNCs: IBM, Oracle, Intel, Samsung
- Consulting: BCG, Bain, Deloitte, KPMG
- Startups: Many alumni have founded successful startups
- Higher Education: 30% pursue MS/PhD abroad
- Civil Services: 20+ IAS/IPS officers
- Entrepreneurship: 100+ entrepreneurs

Notable Alumni:
- Rahul Sharma (CEO, Tech Innovators Inc.)
- Priya Singh (VP Engineering, Microsoft India)
- Amit Patel (Founder, FinTech Startup - valued at $50M)
- Dr. Neha Gupta (Researcher, MIT, USA)

=== VISION & MISSION ===
Vision:
To be a globally recognized center of excellence in education, research, and innovation, nurturing future leaders who contribute positively to society.

Mission:
- Provide quality education aligned with industry needs
- Foster research, innovation, and entrepreneurship
- Develop ethical, socially responsible professionals
- Create an inclusive, diverse learning environment
- Bridge academia-industry gap
- Promote sustainable development

=== CORE VALUES ===
- Excellence in everything we do
- Integrity and ethics
- Innovation and creativity
- Inclusivity and diversity
- Social responsibility
- Lifelong learning
- Collaboration and teamwork

This is Swades University - Where Dreams Take Flight! 🎓✨
"""
    }
    
    return context_db.get(intent, context_db['general'])

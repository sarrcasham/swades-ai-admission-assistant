from src.db.database import init_db
from data.seed_data import seed_database
from src.db.database import SessionLocal

# Initialize database
init_db()
print("✅ Database tables created")

# Seed database
db = SessionLocal()
seed_database(db)
db.close()
print("✅ Database seeded")

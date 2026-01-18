from sqlalchemy import create_engine, inspect
from sqlalchemy.orm import sessionmaker
from src.db.models import Base  # Import from models!
import logging
from src.utils.logger import get_logger
from config import config

logger = get_logger(__name__)

# Create engine based on database type
if "sqlite" in config.DATABASE_URL:
    engine = create_engine(
        config.DATABASE_URL,
        echo=config.DEBUG,
        connect_args={"check_same_thread": False}
    )
else:
    engine = create_engine(
        config.DATABASE_URL,
        echo=config.DEBUG,
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=20
    )

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_db():
    """Dependency for getting database session"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def init_db():
    """Initialize database with tables and seed data"""
    try:
        logger.info("Initializing database...")
        
        # Create tables in a connection context
        with engine.begin() as connection:
            Base.metadata.create_all(bind=connection)
        
        logger.info("Database tables created successfully")
        
        # Verify tables exist
        inspector = inspect(engine)
        tables = inspector.get_table_names()
        logger.info(f"Tables in database: {tables}")
        
        if not tables:
            raise RuntimeError("No tables were created!")
        
        # Seed data
        from data.seed_data import seed_database
        db = SessionLocal()
        try:
            seed_database(db)
            logger.info("Database seeding completed successfully!")
        finally:
            db.close()
        
        logger.info("Database initialization completed successfully!")
        return True
    except Exception as e:
        logger.error(f"Database initialization failed: {e}")
        raise


def close_db():
    """Close database connections"""
    engine.dispose()
    logger.info("Database connections closed")

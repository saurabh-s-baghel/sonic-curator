"""
Database manager for SonicCurator.
Handles database connections, sessions, and initialization.
"""

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from config import settings
from src.database.models import Base
import os

# Database engine and session setup
engine = create_engine(settings.database_url, connect_args={'check_same_thread': False}, echo=settings.debug)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)                     # Session are how interaction occurs with the database


def create_database():
    """Creates database tables based on SQLAlchemy models."""
    if not os.path.exists('./data'):
        os.makedirs('./data')
    Base.metadata.create_all(bind=engine)  # Create tables based on models

    print("✅ Database initialized at:", settings.database_url)

def get_db() -> Session:
    """Provides a database session for API endpoints."""
    db = SessionLocal()  # Create a new session
    try:
        yield db  # Yield the session to be used in API endpoints
    finally:
        db.close()  # Ensure the session is closed after use

def init_db():
    """Initializes the database by creating tables."""
    create_database()  # Create tables based on models
    print("✅ Database setup complete.")


# For testing - run this file directly to create the database
if __name__ == "__main__":
    print("🗄️  Creating database...")
    init_db()
    print("✅ Done!")
    
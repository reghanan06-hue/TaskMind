
import os

from dotenv import load_dotenv

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

# Load environment variables
load_dotenv()

# Get database URL from .env
DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise ValueError("DATABASE_URL not found in .env file")

# Create PostgreSQL engine
engine = create_engine(
    DATABASE_URL,
    echo=True
)

# Base class for SQLAlchemy models
class Base(DeclarativeBase):
    pass


# Create database sessions
SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False
)


# Database dependency for FastAPI
def get_db():
    db = SessionLocal()

    try:
        yield db

    except Exception as e:
        db.rollback()
        print(e)
        raise

    finally:
        db.close()

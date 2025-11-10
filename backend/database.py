import json
from sqlalchemy import create_engine, Column, Integer, String, DateTime, Text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime

# Use SQLite for simplicity, as suggested by the '.db' file extension in the prompt
DATABASE_URL = "sqlite:///./quiz_history.db"

engine = create_engine(
    DATABASE_URL, connect_args={"check_same_thread": False} # Needed only for SQLite
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

# Define the Quiz model
class Quiz(Base):
    __tablename__ = "quizzes"

    id = Column(Integer, primary_key=True, index=True)
    url = Column(String, index=True)
    title = Column(String)
    date_generated = Column(DateTime, default=datetime.utcnow)
    scraped_content = Column(Text, nullable=True) 
    full_quiz_data = Column(Text) 

# Create the database tables
def create_db_and_tables():
    Base.metadata.create_all(bind=engine)
from pydantic import BaseModel, Field
from typing import List
from datetime import datetime

# --- Pydantic Schemas for LLM Output ---

class Question(BaseModel):
    question_text: str = Field(description="The text of the quiz question")
    options: List[str] = Field(description="A list of 4 multiple-choice options")
    correct_answer: str = Field(description="The correct answer from the options list")

class QuizOutput(BaseModel):
    title: str = Field(description="The title of the Wikipedia article")
    summary: str = Field(description="A 2-3 sentence summary of the article content")
    questions: List[Question] = Field(description="A list of 5 to 10 quiz questions")
    key_entities: List[str] = Field(description="A list of 5-7 key people, places, or concepts mentioned")

# --- Pydantic Schemas for API Endpoints ---

class UrlInput(BaseModel):
    url: str

class QuizInfo(BaseModel):
    id: int
    url: str
    title: str
    date_generated: datetime

    # This ensures compatibility when reading from the DB model
    class Config:
        from_attributes = True
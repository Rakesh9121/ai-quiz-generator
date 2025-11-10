import json
from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
import database, models, scraper, llm_quiz_generator
from database import SessionLocal, engine, Quiz
from models import UrlInput, QuizInfo, QuizOutput

# Create all database tables on startup
database.create_db_and_tables()

app = FastAPI()

# --- CORS Middleware Setup ---
# (As requested in Example Code A)
origins = [
    "http://localhost:3000",  # Default React dev server
    "http://localhost:5173",  # Default Vite/React dev server
    # Add any other origins your frontend might run on
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- Database Dependency ---
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# --- Initialize LLM Chain ---
# We create it once on startup
quiz_chain = llm_quiz_generator.get_quiz_generation_chain()


# --- API Endpoints ---

@app.post("/generate_quiz", response_model=QuizOutput)
async def generate_quiz_endpoint(input: UrlInput, db: Session = Depends(get_db)):
    """
    Endpoint 1: Generate a new quiz from a Wikipedia URL.
    """
    # 1. Scrape Wikipedia
    title, content = scraper.scrape_wikipedia(input.url)
    if not content:
        raise HTTPException(status_code=404, detail="Could not scrape content from URL.")

    # 2. Call the LLM generation chain
    try:
        # .invoke() runs the chain
        quiz_data = quiz_chain.invoke({"article_text": content})
    except Exception as e:
        print(f"LLM Generation Error: {e}")
        raise HTTPException(status_code=500, detail="Failed to generate quiz from LLM.")

    # 3. Save to database
    
    # CRUCIAL: Serialize the Pydantic model (dict) into a JSON string
    serialized_quiz_data = json.dumps(quiz_data)

    db_quiz_entry = Quiz(
        url=input.url,
        title=quiz_data.get("title", "Untitled"), # Get title from LLM data
        scraped_content=content,
        full_quiz_data=serialized_quiz_data
    )
    
    db.add(db_quiz_entry)
    db.commit()
    db.refresh(db_quiz_entry)

    # 4. Return the full quiz data (as a dict/JSON)
    return quiz_data


@app.get("/history", response_model=list[QuizInfo])
async def get_quiz_history(db: Session = Depends(get_db)):
    """
    Endpoint 2: Get a simplified list of all past quizzes.
    """
    quizzes = db.query(Quiz).order_by(Quiz.date_generated.desc()).all()
    # The response_model=list[QuizInfo] will automatically filter the fields
    return quizzes


@app.get("/quiz/{quiz_id}")
async def get_specific_quiz(quiz_id: int, db: Session = Depends(get_db)):
    """
    Endpoint 3: Get the full data for one specific quiz.
    """
    quiz_entry = db.query(Quiz).filter(Quiz.id == quiz_id).first()
    
    if not quiz_entry:
        raise HTTPException(status_code=404, detail="Quiz not found.")

    # CRUCIAL: Deserialize the JSON string back into a Python dict
    # so FastAPI can return it as a JSON response.
    full_data = json.loads(quiz_entry.full_quiz_data)
    
    return full_data
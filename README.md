
# AI Wiki Quiz Generator

## Overview
AI Wiki Quiz Generator is a full-stack web application that converts Wikipedia articles into interactive AI-generated quizzes.  
It uses **FastAPI** for the backend, **React** for the frontend, and **LangChain + Google Gemini** for quiz generation.

---

## Tech Stack

- **Backend:** FastAPI, SQLAlchemy, LangChain, Google Gemini API
- **Frontend:** React (Vite)
- **Database:** MySQL
- **Language:** Python 3.10+, JavaScript (ES6+)

---

## Setup Instructions

### Backend Setup

```bash
cd backend
python -m venv venv
venv\Scripts\activate        # For Windows
pip install -r requirements.txt
```

Create a `.env` file in the backend folder:
```
GEMINI_API_KEY="your_api_key_here"
```

Run the FastAPI server:
```bash
uvicorn main:app --reload
```
Backend will run on: **http://127.0.0.1:8000**

---

### Frontend Setup

```bash
cd ../frontend
npm install
npm run dev
```
Frontend will run on: **http://127.0.0.1:5173**

---

## API Endpoints

### **POST /generate_quiz**
**Request:**
```json
{
  "url": "https://en.wikipedia.org/wiki/Artificial_intelligence"
}
```
**Response:**
```json
{
  "title": "Artificial intelligence",
  "questions": [
    {
      "question": "What is the main goal of AI?",
      "options": ["Automation", "Learning", "Optimization", "All of the above"],
      "answer": "All of the above"
    }
  ]
}
```

---

### **GET /history**
**Response:**
```json
[
  {
    "id": 1,
    "title": "Artificial Intelligence",
    "url": "https://en.wikipedia.org/wiki/Artificial_intelligence",
    "date_generated": "2025-11-08T14:30:00"
  }
]
```

---

### **GET /quiz/{quiz_id}**
**Response:**
```json
{
  "id": 1,
  "title": "Artificial Intelligence",
  "questions": [...],
  "related_topics": [...]
}
```

---

## 🤖 LangChain Prompt Template

```python
from langchain.prompts import PromptTemplate

QUIZ_PROMPT = PromptTemplate(
    input_variables=["article_text"],
    template="""
You are an AI quiz generator.

Read the following Wikipedia content and create a structured quiz in JSON format.
Each quiz should include 5–10 multiple-choice questions.

Return the output strictly in JSON with the structure:
{{
  "title": "<article title>",
  "questions": [
    {{
      "question": "<question_text>",
      "options": ["A", "B", "C", "D"],
      "answer": "<correct_option>"
    }}
  ]
}}

Wikipedia content:
{article_text}
"""
)
```

---

## 🧪 Testing Steps

1. Start the **FastAPI backend** (`uvicorn main:app --reload`).
2. Start the **React frontend** (`npm run dev`).
3. Open the app in the browser: **http://127.0.0.1:5173**
4. In **Tab 1 (Generate Quiz):**
   - Enter a Wikipedia URL → Click "Generate Quiz"
5. In **Tab 2 (History):**
   - View all previously generated quizzes and click “View” for details.

---

## 🧾 Sample Data Folder

Inside `sample_data/`:
- `example_urls.txt` — List of Wikipedia URLs tested
- `quiz_output_1.json`, `quiz_output_2.json` — Example backend outputs

---

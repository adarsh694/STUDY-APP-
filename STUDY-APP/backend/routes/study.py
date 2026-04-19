from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
import sys
import os
import shutil

backend_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, backend_dir)

from services.ai import explain_topic, generate_questions, solve_from_image
from utils.mistakes import save_mistake, load_mistakes

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/explain")
def explain(topic: str = Form(...), mode: str = Form(...)):
    result = explain_topic(topic, mode)
    return {"explanation": result}

@app.post("/questions")
def questions(topic: str = Form(...), mode: str = Form(...)):
    result = generate_questions(topic, mode)
    return {"questions": result}

@app.post("/solve-image")
async def solve_image(mode: str = Form(...), file: UploadFile = File(...)):
    temp_path = f"temp_{file.filename}"
    with open(temp_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    result = solve_from_image(temp_path, mode)
    os.remove(temp_path)
    return {"solution": result}

@app.post("/save-mistake")
def mistake(topic: str = Form(...), question: str = Form(...), mode: str = Form(...)):
    save_mistake(topic, question, mode)
    return {"status": "saved"}

@app.get("/mistakes")
def mistakes():
    return {"mistakes": load_mistakes()}
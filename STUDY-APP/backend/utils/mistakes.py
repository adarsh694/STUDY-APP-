import json
import os
from datetime import datetime

MISTAKES_FILE = r"e:\AI_POWERED_STUDYASSISTANT.PY\STUDY-APP\backend\mistakes.json"

def load_mistakes():
    if os.path.exists(MISTAKES_FILE):
        with open(MISTAKES_FILE, "r") as f:
            return json.load(f)
    return []

def save_mistake(topic: str, question: str, mode: str):
    mistakes = load_mistakes()
    mistakes.append({
        "topic": topic,
        "question": question,
        "mode": mode,
        "date": datetime.now().strftime("%Y-%m-%d %H:%M")
    })
    with open(MISTAKES_FILE, "w") as f:
        json.dump(mistakes, f, indent=4)
    print("Mistake saved.")

def show_mistakes():
    mistakes = load_mistakes()
    if not mistakes:
        print("No mistakes recorded yet.")
        return
    print("\n=== YOUR MISTAKE LOG ===")
    for i, m in enumerate(mistakes, 1):
        print(f"{i}. [{m['date']}] Topic: {m['topic']} | Mode: {m['mode']}")
        print(f"   Question: {m['question']}\n")
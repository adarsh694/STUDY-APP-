print("script started")
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from services.ai import explain_topic, generate_questions, solve_from_image
from utils.mistakes import save_mistake, show_mistakes

print("\nWhat do you want to do?")
print("1. Study a topic")
print("2. View my mistakes")
print("3. Solve a problem from image")
choice = input("Enter 1, 2 or 3: ").strip()

if choice == "2":
    show_mistakes()

elif choice == "3":
    image_path = input("Enter full path to your image: ").strip()
    mode = input("Enter mode (casual/exam): ").strip().lower()
    if mode not in ["casual", "exam"]:
        mode = "casual"
    print("\n=== SOLVING FROM IMAGE ===")
    print(solve_from_image(image_path, mode))

else:
    topic = input("Enter a math topic: ")
    mode = input("Enter mode (casual/exam): ").strip().lower()
    if mode not in ["casual", "exam"]:
        mode = "casual"
    print(f"\n=== EXPLANATION ({mode.upper()} MODE) ===")
    print(explain_topic(topic, mode))
    print(f"\n=== PRACTICE QUESTIONS ({mode.upper()} MODE) ===")
    questions = generate_questions(topic, mode)
    print(questions)
    print("\nWhich questions did you get wrong?")
    print("Enter difficulty levels separated by comma or press enter to skip:")
    wrong = input().strip().lower()
    if wrong:
        for line in questions.split("\n"):
            for level in wrong.split(","):
                level = level.strip().upper()
                if line.startswith(level):
                    save_mistake(topic, line, mode)
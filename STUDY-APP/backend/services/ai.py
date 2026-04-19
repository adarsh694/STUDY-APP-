import base64
import sys
import os

# Add backend folder to path
backend_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, backend_dir)

from config import client
from prompts.template import explanation_prompt, questions_prompt, image_prompt

def explain_topic(topic: str, mode: str) -> str:
    chat = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": explanation_prompt(topic, mode)
            }
        ]
    )
    return chat.choices[0].message.content


def generate_questions(topic: str, mode: str) -> str:
    chat = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": questions_prompt(topic, mode)
            }
        ]
    )
    return chat.choices[0].message.content


def solve_from_image(image_path: str, mode: str) -> str:
    with open(image_path, "rb") as f:
        image_data = base64.b64encode(f.read()).decode("utf-8")

    chat = client.chat.completions.create(
        model="meta-llama/llama-4-scout-17b-16e-instruct",
        messages=[
            {
                "role": "user",
                "content": [
                    {
                        "type": "image_url",
                        "image_url": {
                            "url": f"data:image/jpeg;base64,{image_data}"
                        }
                    },
                    {
                        "type": "text",
                        "text": image_prompt(mode)
                    }
                ]
            }
        ]
    )
    return chat.choices[0].message.content
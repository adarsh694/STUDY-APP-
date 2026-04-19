from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv(r"e:\AI_POWERED_STUDYASSISTANT.PY\.env")

API_KEY = os.getenv("GROQ_API_KEY")
client = Groq(api_key=API_KEY)
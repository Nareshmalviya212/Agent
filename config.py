from dotenv import load_dotenv
import os

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

print("Loaded key:", GROQ_API_KEY[:10] if GROQ_API_KEY else "NOT FOUND")
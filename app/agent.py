from dotenv import load_dotenv
import os

# Load .env file
load_dotenv()

from agno.agent import Agent
from agno.models.groq import Groq

from app.calculator import calculator
from app.current_time import current_time
from app.wikipedia_tool import search_wikipedia

# Debug (optional)
print("API Key Loaded:", os.getenv("GROQ_API_KEY")[:10])

agent = Agent(
    model=Groq(
        id="llama-3.3-70b-versatile",
        api_key=os.getenv("GROQ_API_KEY")
    ),
    tools=[
        calculator,
        current_time,
        search_wikipedia
    ],
    markdown=True
)
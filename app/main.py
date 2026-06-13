from fastapi import FastAPI
from app.agent import agent
app = FastAPI()


@app.get("/")
def home():
    return {
        "message": "AI Agent Running"
    }


@app.get("/chat")
def chat(query: str):

    response = agent.run(query)

    return {
        "response": response.content
    }
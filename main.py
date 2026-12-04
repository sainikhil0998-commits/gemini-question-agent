import os

from fastapi import FastAPI, HTTPException
from google import genai
from pydantic import BaseModel

app = FastAPI()


class AgentRequest(BaseModel):
    question: str


@app.post("/ask")
def ask_agent(request: AgentRequest):
    question = request.question.strip()

    if not question:
        raise HTTPException(status_code=400, detail="Please enter a question.")

    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise HTTPException(
            status_code=503,
            detail="Set GEMINI_API_KEY before starting the server.",
        )

    with genai.Client(api_key=api_key) as client:
        response = client.models.generate_content(
            model="gemini-3.1-flash-lite",
            contents=question,
        )

    return {"answer": response.text}
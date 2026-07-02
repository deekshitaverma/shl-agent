from fastapi import FastAPI
from pydantic import BaseModel
from app.search import search_catalog
from app.agent import build_agent_response
import json

app = FastAPI()


# -----------------------------
# Request Schema
# -----------------------------
class Message(BaseModel):
    role: str
    content: str


class ChatRequest(BaseModel):
    messages: list[Message]


# -----------------------------
# Health Check
# -----------------------------
@app.get("/health")
def health():
    return {"status": "ok"}


# -----------------------------
# Chat Endpoint
# -----------------------------
from fastapi import HTTPException
import json

@app.post("/chat")
def chat(request: ChatRequest):
    try:
        result = build_agent_response(request.messages)
        return json.loads(result)

    except Exception as e:
        print(e)  # This prints the real error in the terminal
        raise HTTPException(status_code=500, detail=str(e))
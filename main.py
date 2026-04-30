from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from negotiator import Negotiator
from nlp import extract_price, detect_intent

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

sessions = {}

class ChatRequest(BaseModel):
    message: str
    product: str
    session_id: str

@app.post("/chat")
def chat(req: ChatRequest):
    if req.session_id not in sessions:
        sessions[req.session_id] = Negotiator(req.product)

    bot = sessions[req.session_id]

    price = extract_price(req.message)
    intent = detect_intent(req.message)

    response = bot.generate_response(req.message, price, intent)

    return {"response": response}
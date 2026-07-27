# app/routes/generate.py

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from intent_classifier.infer import classify_intent
from flan_response.generate import generate_legal_response
from datetime import datetime
from pymongo import MongoClient
import os

router = APIRouter()

# MongoDB setup
client = MongoClient(os.getenv("MONGODB_URI", "mongodb://localhost:27017"))
db = client["legal_helper"]
chat_collection = db["chat_history"]

class QueryInput(BaseModel):
    message: str

@router.post("/generate-response")
async def generate_response(query: QueryInput):
    user_message = query.message

    # Step 1: Log user message
    chat_collection.insert_one({
        "sender": "user",
        "message": user_message,
        "timestamp": datetime.utcnow()
    })

    # Step 2: Predict intent
    intent_result = classify_intent(user_message)
    intent = intent_result["intent"]
    confidence = intent_result["confidence"]

    if intent == "uncertain":
        bot_message = "I'm not sure how to help with that. Could you please rephrase?"
    else:
        # Step 3: Generate response from Flan
        bot_message = generate_legal_response(intent, user_message)

    # Step 4: Save bot response
    chat_collection.insert_one({
        "sender": "bot",
        "message": bot_message,
        "timestamp": datetime.utcnow()
    })

    return {
        "intent": intent,
        "confidence": confidence,
        "response": bot_message
    }

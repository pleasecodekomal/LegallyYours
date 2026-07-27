from fastapi import APIRouter
from app.schemas.request_schema import MessageRequest
from app.services.intent import classify_intent

router = APIRouter()

@router.post("/classify")
def classify(req: MessageRequest):
    intent = classify_intent(req.message)
    return {"intent": intent}

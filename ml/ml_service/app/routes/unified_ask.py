from fastapi import APIRouter
from app.schemas.request_schema import AskRequest, AskResponse
from intent_classifier.infer import classify_intent
from query_matcher.minilm_matcher import find_similar_queries
from flan_response.generate import generate_legal_response

router = APIRouter(prefix="/ask", tags=["Unified Ask"])


@router.post("/", response_model=AskResponse)
def ask_legal_assistant(request: AskRequest):
    user_query = request.query
    top_k = request.top_k or 1

    # Step 1: Classify intent
    result = classify_intent(user_query)
    intent = result["intent"]
    confidence = result["confidence"]

    # Step 2: Find similar queries using MiniLM
    similar_matches = find_similar_queries(user_query, top_k=top_k)
    similar_query = similar_matches[0]["text"] if similar_matches else ""

    # Step 3: Generate response from FLAN model
    flan_response = generate_legal_response(
        intent=intent,
        user_query=user_query,
        similar_query=similar_query
    )

    return AskResponse(
        intent=intent,
        confidence=confidence,
        similar_query=similar_query,
        flan_response=flan_response
    )

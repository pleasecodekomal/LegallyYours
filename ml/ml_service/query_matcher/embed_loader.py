# app/routes/query_matcher.py
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from ml.ml_service.query_matcher.minilm_matcher import find_similar_queries  

router = APIRouter()

class QueryInput(BaseModel):
    query: str
    top_k: int = 3

@router.post("/match_query")
def match_query(data: QueryInput):
    try:
        results = find_similar_queries(data.query, data.top_k)
        return {"matches": results}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

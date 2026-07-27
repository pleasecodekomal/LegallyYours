from pydantic import BaseModel, Field
from typing import Optional


class MessageRequest(BaseModel):
    message: str = Field()

    class Config:
        json_schema_extra = {
            "example": {
                "message": "Can I file for divorce under mutual consent?"
            }
        }


class AskRequest(BaseModel):
    query: str = Field()
    top_k: Optional[int] = Field(default=1, description="Number of similar queries to retrieve")

    class Config:
        json_schema_extra = {
            "example": {
                "query": "What can I do if someone posts fake news about me online?",
                "top_k": 1
            }
        }


class AskResponse(BaseModel):
    intent: str
    confidence: float
    similar_query: str
    flan_response: str

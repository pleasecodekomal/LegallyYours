# ml/ml_service/app/main.py

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routes.classify import router as classify_router
from app.routes.generate import router as generate_router
from app.routes.query_matcher import router as query_matcher_router
from app.routes.unified_ask import router as unified_ask_router

app = FastAPI(
    title="Legal Intent Classifier",
    description="API for classifying legal queries and generating legal responses.",
    version="1.0.0"
)

# ✅ Allow requests from frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # Replace with ["http://localhost:3000"] in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ✅ Register all routers
app.include_router(classify_router)
app.include_router(generate_router)
app.include_router(query_matcher_router)
app.include_router(unified_ask_router)

@app.get("/")
def root():
    return {"message": "Welcome to the Legal Intent Classifier API."}

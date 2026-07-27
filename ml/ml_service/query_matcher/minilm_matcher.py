# ml/ml-service/query_matcher/minilm_matcher.py

from sentence_transformers import SentenceTransformer, util
from pymongo import MongoClient
import numpy as np
import os

# Load model once globally
model = SentenceTransformer("all-MiniLM-L6-v2")

# MongoDB setup
MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017")
client = MongoClient(MONGO_URI)
db = client["legalchat"]
collection = db["intent_embeddings"]

# Function to fetch and match
def find_similar_queries(user_query: str, top_k: int = 3):
    query_embedding = model.encode(user_query, convert_to_tensor=True)

    # Fetch all stored embeddings from MongoDB
    stored_data = list(collection.find({}, {"_id": 0}))

    # Extract stored embeddings and compute similarities
    embeddings = [np.array(item["embedding"]) for item in stored_data]
    texts = [item["text"] for item in stored_data]
    labels = [item["label"] for item in stored_data]

    if not embeddings:
        return []

    scores = util.cos_sim(query_embedding, embeddings)[0].cpu().numpy()
    top_indices = np.argsort(scores)[::-1][:top_k]

    results = [
        {
            "text": texts[i],
            "label": labels[i],
            "similarity_score": float(scores[i])
        }
        for i in top_indices
    ]
    return results
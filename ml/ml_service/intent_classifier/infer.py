# ml/ml-service/intent_classifier/infer.py

from transformers import AutoTokenizer, AutoModelForSequenceClassification
import torch
import os
import json

# Define model directory path
MODEL_DIR = os.path.join(os.path.dirname(__file__), "..", "model")
LABEL_MAP_PATH = os.path.join(MODEL_DIR, "intent_label_map.json")

# Load label map
with open(LABEL_MAP_PATH, "r", encoding="utf-8") as f:
    intent_label_map = json.load(f)

# Reverse the intent_label_map to map indices to labels
label_to_intent = {v: k for k, v in intent_label_map.items()}

# Load model and tokenizer from the same directory
model = AutoModelForSequenceClassification.from_pretrained(MODEL_DIR)
tokenizer = AutoTokenizer.from_pretrained(MODEL_DIR)

# Prediction function
def classify_intent(text, threshold=0.5):
    inputs = tokenizer(text, return_tensors="pt", truncation=True, padding=True)
    with torch.no_grad():
        outputs = model(**inputs)
        probs = torch.nn.functional.softmax(outputs.logits, dim=1)
        predicted_label = int(torch.argmax(probs, dim=1).item())
        confidence = probs[0][predicted_label].item()
        intent = label_to_intent.get(predicted_label, "unknown")

        if confidence < threshold:
            return {"intent": "uncertain", "confidence": confidence}
        return {"intent": intent, "confidence": confidence}
    # Interactive testing
if __name__ == "__main__":
    while True:
        user_input = input("Enter a legal query (or type 'exit'): ")
        if user_input.lower() == "exit":
            break
        result = classify_intent(user_input)
        print(result)
    
from transformers import AutoTokenizer, AutoModelForSequenceClassification
import torch

MODEL_PATH = "./model"
tokenizer = AutoTokenizer.from_pretrained(MODEL_PATH)
model = AutoModelForSequenceClassification.from_pretrained(MODEL_PATH)
model.eval()
LABELS = model.config.id2label

def classify_intent(text: str) -> str:
    inputs = tokenizer(text, return_tensors="pt", truncation=True, padding=True)
    with torch.no_grad():
        outputs = model(**inputs)
        probs = torch.nn.functional.softmax(outputs.logits, dim=1)
        confidence, pred_idx = torch.max(probs, dim=1)
        pred_label = LABELS[str(pred_idx.item())]
        return pred_label if confidence.item() >= 0.6 else "uncertain"

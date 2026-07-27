import json
import numpy as np
from collections import Counter
from transformers import (
    AutoTokenizer,
    AutoModelForSequenceClassification,
    Trainer,
    TrainingArguments,
    EvalPrediction,
    DataCollatorWithPadding
)
from datasets import Dataset
from sklearn.model_selection import train_test_split
from evaluate import load

if __name__ == "__main__":
    # Load cleaned data
    with open("model/legal_intents.json", "r", encoding="utf-8") as f:
        data = json.load(f)

    # Extract texts and labels
    texts = [item["text"] for item in data]
    raw_labels = [item["label"] for item in data]

    # Generate label mappings
    label_list = sorted(set(raw_labels))
    label2id = {label: idx for idx, label in enumerate(label_list)}
    id2label = {idx: label for label, idx in label2id.items()}

    # Save label2id map
    with open("model/intent_label_map.json", "w", encoding="utf-8") as f:
        json.dump(label2id, f, indent=2)

    # Convert labels to numerical format
    numeric_labels = [label2id[label] for label in raw_labels]

    num_classes = len(label2id)

    # Total number of samples
    total_samples = len(texts)

    # Dynamically choose test size
    min_test_size = num_classes / total_samples
    safe_test_size = max(0.2, min_test_size)

    try:
        X_train, X_test, y_train, y_test = train_test_split(
            texts,
            numeric_labels,
            test_size=safe_test_size,
            stratify=numeric_labels,
            random_state=42
        )
    except ValueError as e:
        print(f"[⚠] Stratified split failed: {e}\n[→] Falling back to random split.")
        X_train, X_test, y_train, y_test = train_test_split(
            texts,
            numeric_labels,
            test_size=safe_test_size,
            random_state=42
        )
    # Build Dataset objects
    train_dataset = Dataset.from_dict({"text": X_train, "label": y_train})
    test_dataset = Dataset.from_dict({"text": X_test, "label": y_test})

    # Load tokenizer
    tokenizer = AutoTokenizer.from_pretrained("nlpaueb/legal-bert-base-uncased")

    def tokenize_function(examples):
        return tokenizer(examples["text"], padding=True, truncation=True, max_length=128)

    train_dataset = train_dataset.map(tokenize_function, batched=True)
    test_dataset = test_dataset.map(tokenize_function, batched=True)

    # Load model
    model = AutoModelForSequenceClassification.from_pretrained(
        "nlpaueb/legal-bert-base-uncased",
        num_labels=len(label2id),
        id2label=id2label,
        label2id=label2id
    )

    # Load metric
    accuracy = load("accuracy")

    def compute_metrics(eval_pred: EvalPrediction) -> dict:
        logits = eval_pred.predictions
        labels = eval_pred.label_ids
        preds = np.argmax(logits, axis=1)
        result = accuracy.compute(predictions=preds, references=labels)
        return dict(result) if result is not None else {}

    # Training arguments
    training_args = TrainingArguments(
        output_dir="./model",
        eval_strategy="epoch",
        save_strategy="epoch",
        per_device_train_batch_size=8,
        per_device_eval_batch_size=8,
        num_train_epochs=10,
        learning_rate=3e-5,
        logging_steps=10,
        save_total_limit=1,
        load_best_model_at_end=True,
        metric_for_best_model="accuracy",
        logging_strategy="epoch",
        report_to=[],
        lr_scheduler_type="constant"  # ← Keep LR steady

    )

    data_collator = DataCollatorWithPadding(tokenizer=tokenizer)

    # Trainer setup
    trainer = Trainer(
        model=model,
        args=training_args,
        train_dataset=train_dataset,
        eval_dataset=test_dataset,
        compute_metrics=compute_metrics,
        data_collator=data_collator
    )

    # Train
    trainer.train()

    # Save model and tokenizer
    model.save_pretrained("./model")
    tokenizer.save_pretrained("./model")

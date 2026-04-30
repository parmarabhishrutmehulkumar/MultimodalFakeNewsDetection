import pandas as pd
import numpy as np
import os
import torch
from sklearn.model_selection import train_test_split
from transformers import AutoTokenizer, AutoModelForSequenceClassification, TrainingArguments, Trainer
from datasets import Dataset

def train_bert():
    print("Loading datasets for BERT...")
    base_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    fake_path = os.path.join(base_dir, "Fake-News-Detection", "Fake.csv")
    true_path = os.path.join(base_dir, "Fake-News-Detection", "True.csv")
    
    if not os.path.exists(fake_path) or not os.path.exists(true_path):
        print("Error: Datasets not found.")
        return

    df_fake = pd.read_csv(fake_path)
    df_true = pd.read_csv(true_path)

    df_fake["label"] = 0
    df_true["label"] = 1

    # Combining and sampling a smaller subset for speed in this demo
    # In a real scenario, use the full dataset
    df = pd.concat([df_fake, df_true], axis=0).sample(1000, random_state=42)
    df = df[['text', 'label']]
    
    train_df, val_df = train_test_split(df, test_size=0.2, random_state=42)

    model_name = "distilbert-base-uncased"
    tokenizer = AutoTokenizer.from_pretrained(model_name)

    def tokenize_function(examples):
        return tokenizer(examples["text"], padding="max_length", truncation=True)

    train_dataset = Dataset.from_pandas(train_df)
    val_dataset = Dataset.from_pandas(val_df)

    tokenized_train = train_dataset.map(tokenize_function, batched=True)
    tokenized_val = val_dataset.map(tokenize_function, batched=True)

    model = AutoModelForSequenceClassification.from_pretrained(model_name, num_labels=2)

    # Set device
    device = "cuda" if torch.cuda.is_available() else "cpu"
    model.to(device)
    print(f"Training on {device}...")

    training_args = TrainingArguments(
        output_dir="./bert_results",
        num_train_epochs=1,
        per_device_train_batch_size=8,
        per_device_eval_batch_size=8,
        warmup_steps=100,
        weight_decay=0.01,
        logging_dir="./logs",
        logging_steps=10,
        evaluation_strategy="epoch",
        save_strategy="no" # Don't save checkpoints to save space
    )

    trainer = Trainer(
        model=model,
        args=training_args,
        train_dataset=tokenized_train,
        eval_dataset=tokenized_val,
    )

    print("Starting training...")
    trainer.train()

    print("Saving BERT model...")
    save_path = os.path.join(os.path.dirname(__file__), "bert_model")
    model.save_pretrained(save_path)
    tokenizer.save_pretrained(save_path)
    print("BERT training complete!")

if __name__ == "__main__":
    train_bert()

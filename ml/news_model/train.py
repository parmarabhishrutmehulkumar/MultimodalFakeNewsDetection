import pandas as pd
import numpy as np
import pickle
import re
import string
import os
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report

def wordopt(text):
    text = text.lower()
    text = re.sub('\[.*?\]', '', text)
    text = re.sub("\\W"," ",text) 
    text = re.sub('https?://\S+|www\.\S+', '', text)
    text = re.sub('<.*?>+', '', text)
    text = re.sub('[%s]' % re.escape(string.punctuation), '', text)
    text = re.sub('\n', '', text)
    text = re.sub('\w*\d\w*', '', text)    
    return text

def train_model():
    print("Loading datasets...")
    # Update paths according to the structure
    base_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    fake_path = os.path.join(base_dir, "Fake-News-Detection", "Fake.csv")
    true_path = os.path.join(base_dir, "Fake-News-Detection", "True.csv")
    
    if not os.path.exists(fake_path) or not os.path.exists(true_path):
        print(f"Error: Datasets not found at {fake_path} or {true_path}")
        return

    df_fake = pd.read_csv(fake_path)
    df_true = pd.read_csv(true_path)

    df_fake["class"] = 0
    df_true["class"] = 1

    # Combining
    df = pd.concat([df_fake, df_true], axis=0)
    
    # We only need text and class
    df = df[['text', 'class']]
    
    # Shuffle
    df = df.sample(frac=1).reset_index(drop=True)

    print("Preprocessing text...")
    df['text'] = df['text'].apply(wordopt)

    x = df["text"]
    y = df["class"]

    x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.25, random_state=42)

    print("Vectorizing...")
    vectorization = TfidfVectorizer()
    xv_train = vectorization.fit_transform(x_train)
    xv_test = vectorization.transform(x_test)

    print("Training Logistic Regression...")
    model = LogisticRegression()
    model.fit(xv_train, y_train)

    print("Evaluating...")
    pred_lr = model.predict(xv_test)
    print(classification_report(y_test, pred_lr))

    print("Saving artifacts...")
    save_dir = os.path.dirname(os.path.abspath(__file__))
    pickle.dump(model, open(os.path.join(save_dir, "model.pkl"), "wb"))
    pickle.dump(vectorization, open(os.path.join(save_dir, "vectorizer.pkl"), "wb"))
    print("Done!")

if __name__ == "__main__":
    train_model()

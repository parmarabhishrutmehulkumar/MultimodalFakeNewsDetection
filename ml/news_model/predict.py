import pickle
import re
import string
import numpy as np
import os

# Load model and vectorizer once
MODEL_PATH = os.path.join(os.path.dirname(__file__), "model.pkl")
VECTORIZER_PATH = os.path.join(os.path.dirname(__file__), "vectorizer.pkl")

model = None
vectorizer = None

def load_artifacts():
    global model, vectorizer
    if model is None or vectorizer is None:
        if os.path.exists(MODEL_PATH) and os.path.exists(VECTORIZER_PATH):
            model = pickle.load(open(MODEL_PATH, "rb"))
            vectorizer = pickle.load(open(VECTORIZER_PATH, "rb"))
        else:
            print("Warning: Model artifacts not found. Please run train.py first.")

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

def predict_news(text: str):
    load_artifacts()
    if model is None or vectorizer is None:
        return {"error": "Model not trained"}

    clean_text = wordopt(text)
    xv_text = vectorizer.transform([clean_text])
    
    # Prediction
    prediction_prob = model.predict_proba(xv_text)[0]
    prediction_class = np.argmax(prediction_prob)
    confidence = float(np.max(prediction_prob))
    
    label = "Real" if prediction_class == 1 else "Fake"
    
    # Explanation: Top contributing words
    # Get feature names
    feature_names = vectorizer.get_feature_names_out()
    
    # Get the coefficients for the current prediction
    # model.coef_ is [1, n_features] for binary
    coefs = model.coef_[0]
    
    # Indices of non-zero elements in the transformed text
    indices = xv_text.nonzero()[1]
    
    # Filter coefficients for words present in the text
    word_coefs = [(feature_names[i], coefs[i]) for i in indices]
    
    # Sort based on contribution
    # If Real (1), positive coefs contribute most. If Fake (0), negative coefs contribute most.
    if prediction_class == 1:
        # Sort by most positive
        explanation = sorted(word_coefs, key=lambda x: x[1], reverse=True)[:5]
    else:
        # Sort by most negative
        explanation = sorted(word_coefs, key=lambda x: x[1])[:5]
        
    return {
        "prediction": label,
        "confidence": round(confidence, 4),
        "explanation": [w[0] for w in explanation]
    }

if __name__ == "__main__":
    # Test
    load_artifacts()
    if model:
        print(predict_news("This is a test news about something real."))

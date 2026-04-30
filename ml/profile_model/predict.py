import pickle
import numpy as np
import os
import math

MODEL_PATH = os.path.join(os.path.dirname(__file__), "profile_model.pkl")
model = None

def calculate_entropy(s):
    if not s: return 0
    prob = [float(s.count(c)) / len(s) for c in dict.fromkeys(list(s))]
    entropy = - sum([p * math.log(p) / math.log(2.0) for p in prob])
    return entropy

def load_profile_model():
    global model
    if model is None:
        if os.path.exists(MODEL_PATH):
            model = pickle.load(open(MODEL_PATH, "rb"))

def predict_profile(data: dict):
    load_profile_model()
    if model is None:
        return {"error": "Profile model not trained"}

    # Feature engineering
    ratio = data['followers'] / (data['following'] + 1)
    frequency = data['posts'] / (data['account_age_days'] + 1)
    entropy = calculate_entropy(data['username'])
    # Bio length / profile pic etc as completeness
    completeness = 0.5
    if data.get('bio'): completeness += 0.2
    if data.get('has_profile_pic'): completeness += 0.3
    
    features = np.array([[ratio, frequency, entropy, completeness]])
    
    prediction_prob = model.predict_proba(features)[0]
    prediction_class = np.argmax(prediction_prob)
    confidence = float(np.max(prediction_prob))
    
    label = "Suspicious" if prediction_class == 1 else "Genuine"
    risk_score = int(prediction_prob[1] * 100)
    
    # Simple explanation logic based on features
    explanation = []
    if ratio < 0.1: explanation.append("Low follower/following ratio")
    if frequency > 5: explanation.append("High posting frequency")
    if entropy > 4: explanation.append("Random-looking username")
    if completeness < 0.6: explanation.append("Incomplete profile details")
    
    if not explanation:
        explanation.append("Normal behavior patterns")

    return {
        "prediction": label,
        "risk_score": risk_score,
        "confidence": round(confidence, 4),
        "explanation": explanation
    }

import pandas as pd
import numpy as np
import pickle
import os
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
import math

def calculate_entropy(s):
    prob = [float(s.count(c)) / len(s) for c in dict.fromkeys(list(s))]
    entropy = - sum([p * math.log(p) / math.log(2.0) for p in prob])
    return entropy

def generate_synthetic_data(n=1000):
    data = []
    for _ in range(n):
        is_bot = np.random.choice([0, 1], p=[0.7, 0.3])
        
        if is_bot:
            # Bot characteristics
            followers = np.random.randint(0, 100)
            following = np.random.randint(500, 5000)
            posts = np.random.randint(0, 50)
            age = np.random.randint(1, 30)
            completeness = np.random.uniform(0.1, 0.5)
            username = "user" + str(np.random.randint(100000, 999999))
        else:
            # Human characteristics
            followers = np.random.randint(100, 10000)
            following = np.random.randint(100, 1000)
            posts = np.random.randint(50, 1000)
            age = np.random.randint(30, 3650)
            completeness = np.random.uniform(0.7, 1.0)
            username = "john_doe_" + str(np.random.randint(1, 100))

        ratio = followers / (following + 1)
        frequency = posts / (age + 1)
        entropy = calculate_entropy(username)
        
        data.append([ratio, frequency, entropy, completeness, is_bot])
    
    df = pd.DataFrame(data, columns=['ratio', 'frequency', 'entropy', 'completeness', 'label'])
    return df

def train_profile_model():
    print("Generating synthetic profile data...")
    df = generate_synthetic_data(2000)
    
    X = df.drop('label', axis=1)
    y = df['label']
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    print("Training Random Forest for Profile detection...")
    model = RandomForestClassifier(n_estimators=100)
    model.fit(X_train, y_train)
    
    print("Evaluating...")
    y_pred = model.predict(X_test)
    print(classification_report(y_test, y_pred))
    
    print("Saving profile model...")
    save_dir = os.path.dirname(os.path.abspath(__file__))
    pickle.dump(model, open(os.path.join(save_dir, "profile_model.pkl"), "wb"))
    print("Done!")

if __name__ == "__main__":
    train_profile_model()

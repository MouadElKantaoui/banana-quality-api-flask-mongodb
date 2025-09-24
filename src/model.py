import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
import joblib
import os

df = pd.read_csv(os.path.join("..", "data", "banana_quality.csv"))

X = df.drop("Quality", axis=1)
y = df["Quality"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = RandomForestClassifier()
model.fit(X_train, y_train)

os.makedirs("../models", exist_ok=True)
joblib.dump(model, "../models/banana_quality.pkl")
print("✅ Modèle sauvegardé dans models/banana_quality.pkl")

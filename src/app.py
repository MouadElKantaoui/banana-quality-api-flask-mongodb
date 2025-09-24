from flask import Flask, request, jsonify
from pymongo import MongoClient
import joblib
import numpy as np
import os

app = Flask(__name__)

model_path = os.path.join("..", "models", "banana_quality.pkl")
model = joblib.load(model_path)

client = MongoClient("mongodb://localhost:27017/")
db = client["banana_db"]
collection = db["predictions"]

@app.route("/predictQuality", methods=["POST"])
def predict_quality():
    data = request.get_json()
    input_features = np.array([list(data.values())])
    prediction = model.predict(input_features)[0]
    proba = model.predict_proba(input_features).max()
    collection.insert_one({
        "input": data,
        "prediction": prediction,
        "probability": float(proba)
    })
    return jsonify({
        "prediction": prediction,
        "probability": proba
    })

if __name__ == "__main__":
    app.run(debug=True, port=5000)

from flask import Flask, request, jsonify
import joblib
import numpy as np

app = Flask(__name__)

model = joblib.load("irrigation_model.pkl")

print("Model loaded")
print("Is trained:", hasattr(model, "estimators_"))

@app.route("/")
def home():
    return "API is running"

@app.route("/predict", methods=["POST"])
def predict():
    data = request.json["features"]
    
    print("Received:", data)

    data = np.array(data).reshape(1, -1)

    prediction = model.predict(data)
    
    return jsonify({
        "prediction": int(prediction[0])
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
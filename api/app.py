from flask import Flask, request, jsonify
from src.predict import predict
from src.utils import validate_input, setup_logger
import logging

app = Flask(__name__)

# Setup logging
setup_logger()

@app.route("/")
def home():
    return "Diabetes Prediction API is running"

@app.route("/predict", methods=["POST"])
def predict_api():
    try:
        data = request.json["features"]

        validate_input(data)

        result = predict(data)

        logging.info(f"Prediction success: {result}")

        return jsonify({"prediction": int(result)})

    except Exception as e:
        logging.error(f"Error: {str(e)}")

        return jsonify({"error": str(e)})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
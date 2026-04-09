import joblib
import logging
import os

def load_model(path="models/diabetes_pipeline.pkl"):
    return joblib.load(path)

def validate_input(data):
    if len(data) != 8:
        raise ValueError("Input must contain 8 features")

def setup_logger():
    os.makedirs("logs", exist_ok=True)

    logging.basicConfig(
        filename="logs/app.log",
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )
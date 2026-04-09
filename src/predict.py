from src.utils import load_model

def predict(data):
    model = load_model()
    prediction = model.predict([data])
    return int(prediction[0])
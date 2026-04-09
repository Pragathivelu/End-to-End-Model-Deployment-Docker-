import joblib
from src.data_loader import load_data
from src.preprocessing import split_data
from src.model import get_pipeline

def train_model():
    data = load_data("data/diabetes.csv")

    X_train, X_test, y_train, y_test = split_data(data)

    model = get_pipeline()
    model.fit(X_train, y_train)

    joblib.dump(model, "models/diabetes_pipeline.pkl")

    print("Model trained and saved successfully!")

if __name__ == "__main__":
    train_model()
# Diabetes Prediction System (End-to-End ML + API + Deployment Ready)

## 📌 Project Overview

This project is an end-to-end Machine Learning system that predicts whether a patient is diabetic based on medical attributes. It follows a **real-world production pipeline**, including data preprocessing, model training, API development, logging, testing, and deployment readiness using Docker.

---

## 🎯 Objective

* Predict diabetes outcome (0 or 1)
* Handle imbalanced data using SMOTE
* Build a production-ready ML pipeline
* Expose the model via API for real-time predictions

---

## 🧱 Project Structure

```text
diabetes_project/
│
├── src/                      # Core ML logic
│   ├── __init__.py
│   ├── data_loader.py
│   ├── preprocessing.py
│   ├── model.py
│   ├── train.py
│   ├── predict.py
│   ├── utils.py
│
├── api/                      # API layer
│   ├── app.py
│   └── schemas.py
│
├── data/                     # Dataset
│   └── diabetes.csv
│
├── models/                   # Saved model
│   └── diabetes_pipeline.pkl
│
├── config/                   # Configuration (optional)
│   └── config.yaml
│
├── tests/                    # Unit tests
│   └── test_model.py
│
├── logs/                     # Logs generated during API calls
│
├── requirements.txt
├── README.md
└── main.py
```

---

## 📊 Dataset Description

The dataset contains medical attributes such as:

* Pregnancies
* Glucose
* Blood Pressure
* Skin Thickness
* Insulin
* BMI
* Diabetes Pedigree Function
* Age

### 🎯 Target Variable

* `Outcome`

  * 0 → Non-diabetic
  * 1 → Diabetic

---

## ⚙️ Workflow

### 1️⃣ Data Loading

* Data is loaded using Pandas

### 2️⃣ Preprocessing

* Train-test split with stratification
* Feature-target separation

### 3️⃣ Handling Imbalance

* Applied **SMOTE** inside pipeline

### 4️⃣ Model Building

* Algorithm: **Decision Tree Classifier**
* Hyperparameters:

  * max_depth = 3
  * min_samples_split = 5
  * min_samples_leaf = 2

### 5️⃣ Pipeline

* Combined SMOTE + Model using `Pipeline`

### 6️⃣ Model Saving

* Saved using `joblib`:

```
models/diabetes_pipeline.pkl
```

---

## 📈 Model Evaluation

* Accuracy Score
* Confusion Matrix
* Classification Report
* ROC-AUC Score


---

## 🧪 Testing

* Unit test implemented using `unittest`
* Ensures model prediction output is valid

Run tests:

```bash
python -m unittest tests/test_model.py
```

---

## 🌐 API Usage

### ▶️ Run API

```bash
python api/app.py
```

---

### 🔮 Prediction Endpoint

**POST** `/predict`

#### Sample Request

```json
{
  "features": [6,148,72,35,0,33.6,0.627,50]
}
```

#### Sample Response

```json
{
  "prediction": 1
}
```

---

## 📜 Logging

* Logs are stored in:

```
logs/app.log
```

* Includes:

  * Predictions
  * Errors

---

## ▶️ How to Run the Project

### 1. Clone Repository

```bash
git clone https://github.com/your-username/diabetes_project.git
cd diabetes_project
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Train Model

```bash
python src/train.py
```

### 4. Run API

```bash
python api/app.py
```

---

## 🐳 Deployment (Docker Ready)

This project is fully prepared for containerization using Docker.

👉 Next step:

* Add Dockerfile
* Build image
* Run container

---

## 🧠 Key Learnings

* End-to-end ML pipeline design
* Handling imbalanced datasets (SMOTE)
* Model packaging and reuse
* API development using Flask
* Logging and testing
* Project structuring for production


---

## 👨‍💻 Author

**Pragathi Velu**
Machine Learning & AI Enthusiast

---

## ⭐ Support

If you like this project, give it a ⭐ on GitHub!

# ❤️ Heart Disease Prediction System

A Machine Learning based full-stack application that predicts the risk of heart disease using patient health information.

Built with **Python, Scikit-learn, FastAPI, and Streamlit**.

---

## 🚀 Features

- Machine Learning based prediction
- FastAPI REST API backend
- Streamlit interactive frontend
- Data preprocessing pipeline
- Trained ML model integration
- Real-time prediction

---

## 🛠️ Tech Stack

**Language**
- Python

**Machine Learning**
- Pandas
- NumPy
- Scikit-learn
- Random Forest Classifier

**Backend**
- FastAPI
- Uvicorn

**Frontend**
- Streamlit

**Model Storage**
- Joblib

---

## 📂 Project Structure

```
heart-disease-prediction/

├── api/
│   ├── main.py
│   ├── prediction.py
│   └── schemas.py
│
├── data/
│   └── heart.csv
│
├── models/
│   ├── heart_model.pkl
│   ├── scaler.pkl
│   └── encoder.pkl
│
├── src/
│   └── train.py
│
├── streamlit_app/
│   └── app.py
│
├── requirements.txt
└── README.md
```

---

## 🤖 Machine Learning Workflow

1. Data Collection  
2. Data Cleaning  
3. Feature Encoding  
4. Feature Scaling  
5. Model Training  
6. Prediction through API  

---

## 📊 Model

Algorithm:

```
Random Forest Classifier
```

Accuracy:

```
87.5%
```

---

## ▶️ Run Project

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Train Model

```bash
python src/train.py
```

### Start FastAPI

```bash
cd api
uvicorn main:app --reload
```

API Docs:

```
http://127.0.0.1:8000/docs
```

### Start Streamlit

```bash
cd streamlit_app
streamlit run app.py
```

---

## 📌 Input Features

- Age
- Sex
- Chest Pain Type
- Blood Pressure
- Cholesterol
- Maximum Heart Rate
- Exercise Angina
- ST Slope
- Other health parameters

---

## 🔮 Future Improvements

- Cloud deployment
- User authentication
- Prediction history
- Model improvement

---

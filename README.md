# 🏠 House Price Prediction App

A Machine Learning powered web application built using **Streamlit** that predicts house prices based on selected features.

This project demonstrates the complete ML pipeline:
- Data preprocessing
- Feature selection
- Model training using XGBoost
- Model deployment using Streamlit

---

## 🚀 Live Demo
https://house-price-predictor-application.streamlit.app/

---

## 📂 Project Structure

```
HOUSE-PRICE-PREDICTION-APP/
│
├── app.py # Streamlit application
├── requirements.txt # Project dependencies
├── xgb_simple.pkl # Trained XGBoost model
├── top_features.pkl # Selected top features
├── .gitignore
└── README.md
```

---

## 🛠️ Tech Stack

- Python
- Pandas
- NumPy
- Scikit-learn
- XGBoost
- Streamlit

---
### 📥 Data Source

The dataset was sourced from:

[Kaggle Housing Dataset]([(https://www.kaggle.com/competitions/house-prices-advanced-regression-techniques/data]) 


---

## 📊 Model Information

- Algorithm Used: **XGBoost Regressor**
- Feature Selection: Top important features extracted from training phase
- Output: Predicted House Price

---

## ⚙️ How to Run Locally

### 1️⃣ Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/house-price-prediction-app.git
cd house-price-prediction-app
```
## 2️⃣ Create virtual environment
```
python -m venv venv
```

Activate environment:

Windows:
```
venv\Scripts\activate
```
Mac/Linux:
```
source venv/bin/activate
```
## 3️⃣ Install dependencies
```
pip install -r requirements.txt
```
## 4️⃣ Run the Streamlit app
```
streamlit run app.py
```
Open the browser at:
```
http://localhost:8501
```
---
## 📈 Features of the App

- Interactive user input

- Real-time price prediction

- Clean UI using Streamlit

- Lightweight deployment-ready structure
---


## 👩‍💻 Author

Neha Shukla

# 💳 Credit Card Fraud Detection System

A machine learning web application that detects fraudulent credit card transactions in real-time.

## 🔗 Live Demo
[Click here](#) ← deployment ke baad link add karna

## 📊 Model Performance

| Model | Accuracy | Precision | Recall | F1 Score | AUC-ROC |
|-------|----------|-----------|--------|----------|---------|
| Logistic Regression | 97.38% | 5.73% | 91.84% | 10.78% | 0.9697 |
| Random Forest | 99.94% | 82.47% | 81.63% | 82.05% | 0.9688 |
| **XGBoost** | **99.93%** | **75.22%** | **86.73%** | **80.57%** | **0.9801** |

**Best Model: XGBoost (AUC-ROC: 0.9801)**

## 📁 Dataset
- **Name:** Credit Card Fraud Detection
- **Source:** https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud
- **Size:** 284,807 transactions
- **Fraud:** 492 cases (0.17%)

## ✨ Features
- 🔍 Real-time fraud detection
- 📊 3 ML models compared (LR, RF, XGBoost)
- ⚖️ Class imbalance handled with SMOTE
- 🧠 SHAP explainability — why was it fraud?
- 🧪 What-If Simulator — tweak values, see prediction change
- 📋 Transaction history stored in SQLite

## 🛠️ Tech Stack
- **ML:** Scikit-learn, XGBoost, imbalanced-learn, SHAP
- **Backend:** Flask
- **Database:** SQLite
- **Frontend:** Bootstrap 5

## 🚀 Run Locally

### 1. Clone the repo
git clone https://github.com/yourusername/credit_card_fraud_detection.git
cd credit_card_fraud_detection

### 2. Install dependencies
pip install -r requirements.txt

### 3. Run the app
python app.py

### 4. Open browser
http://127.0.0.1:5000

## 📂 Project Structure
credit_card_fraud_detection/
├── train_model.ipynb    ← EDA + Model Training
├── app.py               ← Flask Backend
├── database.py          ← SQLite History
├── model.pkl            ← Trained XGBoost Model
├── scaler.pkl           ← StandardScaler
├── features.pkl         ← Feature Names
├── templates/           ← HTML Templates
│   ├── index.html
│   ├── result.html
│   └── history.html
└── static/              ← CSS + Charts
    └── style.css
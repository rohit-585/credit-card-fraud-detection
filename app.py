from flask import Flask, render_template, request
import numpy as np
import pickle
import shap
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import os
from database import save_transaction, get_history

app = Flask(__name__)

# Load model files
model         = pickle.load(open("model.pkl", "rb"))
scaler        = pickle.load(open("scaler.pkl", "rb"))
feature_names = pickle.load(open("features.pkl", "rb"))

# SHAP explainer
explainer = shap.TreeExplainer(model)

@app.route('/')
def home():
    return render_template("index.html", features=feature_names)

@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Get input
        input_data = {f: float(request.form[f]) for f in feature_names}
        input_array = np.array([[input_data[f] for f in feature_names]])

        # Scale
        input_scaled = scaler.transform(input_array)

        # Predict
        prediction  = model.predict(input_scaled)[0]
        confidence  = round(model.predict_proba(input_scaled)[0][prediction] * 100, 2)
        result      = "Fraud" if prediction == 1 else "Legitimate"

        # SHAP chart
        # SHAP chart
        shap_values = explainer.shap_values(input_scaled)
        vals = shap_values[0][0] if isinstance(shap_values, list) else shap_values[0]
        indices = np.argsort(np.abs(vals))[-10:]
        plt.figure(figsize=(8, 4))
        plt.barh([feature_names[i] for i in indices],
                 [vals[i] for i in indices],
                 color=['tomato' if v > 0 else 'steelblue' 
                       for v in [vals[i] for i in indices]])
        plt.title("Top Features Influencing This Prediction")
        plt.xlabel("SHAP Value")
        plt.tight_layout()
        shap_path = os.path.join('static', 'shap_single.png')
        plt.savefig(shap_path)
        plt.close()

        # Save to database
        save_transaction(result, confidence, input_data)

        return render_template("result.html",
                               result=result,
                               confidence=confidence,
                               prediction=int(prediction),
                               input_data=input_data,
                               features=feature_names)
    except Exception as e:
        return f"Error: {e}"

@app.route('/whatif', methods=['POST'])
def whatif():
    try:
        input_data = {f: float(request.form[f]) for f in feature_names}
        input_array = np.array([[input_data[f] for f in feature_names]])
        input_scaled = scaler.transform(input_array)

        prediction = model.predict(input_scaled)[0]
        confidence = round(model.predict_proba(input_scaled)[0][prediction] * 100, 2)
        result     = "Fraud" if prediction == 1 else "Legitimate"

        return render_template("result.html",
                               result=result,
                               confidence=confidence,
                               prediction=int(prediction),
                               input_data=input_data,
                               features=feature_names)
    except Exception as e:
        return f"Error: {e}"

@app.route('/history')
def history():
    records = get_history()
    return render_template("history.html", records=records)

if __name__ == "__main__":
    app.run(debug=True)
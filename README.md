# 🏥 Hospital Readmission Prediction System

## 📌 Problem Statement

Hospital readmissions within 30 days cost millions and indicate poor patient outcomes.
This project predicts whether a diabetic patient is likely to be readmitted using Machine Learning.

---

## 🚀 Features

* Predict readmission risk (High / Low)
* Confidence score
* Interactive dashboard (Chart.js)
* Patient history tracking
* MySQL database integration

---

## 🧠 Machine Learning

* Models used:

  * Logistic Regression
  * Random Forest
  * XGBoost
  * LightGBM (Best)
* Evaluation Metrics:

  * Accuracy
  * F1 Score
  * ROC-AUC

---

## 📊 Dataset

* Diabetes 130-US Hospitals dataset (~100k records)

---

## ⚙️ Tech Stack

* Python, Flask
* Scikit-learn, XGBoost, LightGBM
* MySQL
* HTML, CSS, Chart.js

---

## 📂 Project Structure

```
backend/
notebook/
data/
```

---

## ▶️ How to Run

### 1. Clone repo

```
git clone https://github.com/your-username/hospital-readmission-prediction.git
```

### 2. Install dependencies

```
pip install -r requirements.txt
```

### 3. Run Flask app

```
cd backend
python app.py
```

### 4. Open browser

```
http://127.0.0.1:5000/
```

---

## 📸 Screenshots

(Add screenshots of your UI here)

---

## 🧠 Key Insights

* Prior inpatient visits strongly influence readmission
* Higher medications correlate with higher risk
* Abnormal HbA1c increases readmission probability

---

## 💡 Future Improvements

* SHAP explainability
* Deployment (Render / AWS)
* User authentication

---

## 👨‍💻 Author

Rudraksh Dosi

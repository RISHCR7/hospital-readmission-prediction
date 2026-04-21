from flask import Flask, request, jsonify, render_template
import pickle
import numpy as np
import pandas as pd
from models import db, Patient

app = Flask(__name__)

# Database config
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:#Rishi123@localhost/hospital_db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db.init_app(app)

# Load model & preprocessors
model = pickle.load(open('model.pkl', 'rb'))
scaler = pickle.load(open('scaler.pkl', 'rb'))
encoders = pickle.load(open('encoders.pkl', 'rb'))

# Create DB
with app.app_context():
    db.create_all()

def preprocess_input(data):
    df = pd.DataFrame([data])

    for col in encoders:
        if col in df.columns:
            value = str(df[col].iloc[0])

            if value in encoders[col].classes_:
                df[col] = encoders[col].transform([value])
            else:
                df[col] = [0]   # fallback for unseen values

    # Ensure correct column order (VERY IMPORTANT)
    df = df.reindex(columns=model.feature_names_in_, fill_value=0)

    # Scale
    df_scaled = scaler.transform(df)
    df = pd.DataFrame(df_scaled, columns=model.feature_names_in_)

    return df
    
    # Scale numeric
    df = scaler.transform(df)
    
    return df

@app.route('/predict', methods=['POST'])
def predict():
    data = request.json
    
    processed = preprocess_input(data)
    
    prediction = model.predict(processed)[0]
    prob = model.predict_proba(processed)[0][1]
    
    result = "High Risk" if prediction == 1 else "Low Risk"
    
    # Save to DB
    patient = Patient(
        age=data.get('age'),
        gender=data.get('gender'),
        num_medications=data.get('num_medications'),
        num_lab_procedures=data.get('num_lab_procedures'),
        num_prior_visits=data.get('number_inpatient'),
        diagnosis=data.get('diag_1'),
        hba1c_result=data.get('A1Cresult'),
        prediction=result,
        confidence=float(prob)
    )
    
    db.session.add(patient)
    db.session.commit()
    
    return jsonify({
        "prediction": result,
        "confidence": round(prob * 100, 2)
    })

@app.route('/history', methods=['GET'])
def history():
    patients = Patient.query.order_by(Patient.timestamp.desc()).all()
    
    data = []
    for p in patients:
        data.append({
            "age": p.age,
            "gender": p.gender,
            "prediction": p.prediction,
            "confidence": p.confidence,
            "time": p.timestamp.strftime("%Y-%m-%d %H:%M")
        })
    
    return jsonify(data)

@app.route('/stats', methods=['GET'])
def stats():
    total = Patient.query.count()
    high_risk = Patient.query.filter_by(prediction="High Risk").count()
    
    return jsonify({
        "total_predictions": total,
        "high_risk_cases": high_risk,
        "low_risk_cases": total - high_risk
    })

@app.route('/')
def home():
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)
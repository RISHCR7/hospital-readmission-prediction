from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class Patient(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    age = db.Column(db.String(20))
    gender = db.Column(db.String(10))
    num_medications = db.Column(db.Integer)
    num_lab_procedures = db.Column(db.Integer)
    num_prior_visits = db.Column(db.Integer)
    diagnosis = db.Column(db.String(50))
    hba1c_result = db.Column(db.String(20))
    prediction = db.Column(db.String(20))
    confidence = db.Column(db.Float)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
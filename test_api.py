import requests

data = {
    "age": "[60-70)",
    "gender": "Male",
    "num_medications": 15,
    "num_lab_procedures": 40,
    "number_inpatient": 2,
    "diag_1": "250.83",
    "A1Cresult": ">8"
}

response = requests.post("http://127.0.0.1:5000/predict", json=data)
print(response.json())
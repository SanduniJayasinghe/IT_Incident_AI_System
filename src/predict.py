import joblib

model = joblib.load("models/incident_classifier.joblib")

tickets = [
    "My laptop cannot connect to office WiFi",
    "Microsoft Excel keeps crashing",
    "I forgot my password and cannot log in",
    "My printer is not working"
]

for ticket in tickets:
    prediction = model.predict([ticket])[0]
    print("Incident:", ticket)
    print("Predicted category:", prediction)
    print("-" * 40)

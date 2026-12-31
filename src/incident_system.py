import json
import joblib
from src.foundation_model import generate_guidance

model = joblib.load("models/incident_classifier.joblib")

def process_incident(ticket):
    category = model.predict([ticket])[0]
    guidance = generate_guidance(ticket, category)

    return {
        "incident": ticket,
        "predicted_category": category,
        "guidance": guidance
    }

if __name__ == "__main__":
    ticket = "My laptop cannot connect to office WiFi"
    result = process_incident(ticket)
    print(json.dumps(result, indent=4))

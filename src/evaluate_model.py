import json
import joblib
import pandas as pd
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split

df = pd.read_csv("data/incidents.csv")

X_train, X_test, y_train, y_test = train_test_split(
    df["description"], df["category"],
    test_size=0.25, random_state=42, stratify=df["category"]
)

model = joblib.load("models/incident_classifier.joblib")
predictions = model.predict(X_test)
accuracy = accuracy_score(y_test, predictions)

threshold = 0.80
approved = accuracy >= threshold

result = {
    "accuracy": round(accuracy, 4),
    "threshold": threshold,
    "status": "APPROVED" if approved else "REJECTED"
}

with open("models/evaluation.json", "w") as f:
    json.dump(result, f, indent=4)

print(json.dumps(result, indent=4))

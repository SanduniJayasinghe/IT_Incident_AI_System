import pandas as pd
import joblib
from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.svm import LinearSVC
from sklearn.metrics import accuracy_score, classification_report

df = pd.read_csv("data/incidents.csv")

X_train, X_test, y_train, y_test = train_test_split(
    df["description"],
    df["category"],
    test_size=0.25,
    random_state=42,
    stratify=df["category"],
)

model = Pipeline(
    [("tfidf", TfidfVectorizer(ngram_range=(1, 2))), ("classifier", LinearSVC())]
)

model.fit(X_train, y_train)
predictions = model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)

print("Model evaluation")
print("----------------")
print("Accuracy:", round(accuracy * 100, 2), "%")
print(classification_report(y_test, predictions))

threshold = 0.8

if accuracy < threshold:
    print("MODEL REJECTED: Accuracy is below 80%.")
    raise SystemExit(1)

print("MODEL APPROVED.")

Path("models").mkdir(exist_ok=True)
joblib.dump(model, "models/incident_classifier.joblib")

print("Model saved successfully!")

# AI-Powered IT Incident Classification and Intelligent Resolution System

## 1. Project Overview

This project demonstrates an AI-powered IT incident management system that classifies IT support tickets and generates intelligent troubleshooting guidance.

The system uses a custom Machine Learning model to classify incidents into four categories:

- Network
- Software
- Access
- Hardware

It also integrates Google's Gemini Foundation Model API to generate incident summaries and troubleshooting recommendations.

## 2. System Architecture

The system consists of the following components:

1. **Synthetic Dataset:** Contains sample IT incident descriptions and their categories.
2. **Machine Learning Model:** Uses TF-IDF vectorisation and Linear Support Vector Classification (LinearSVC).
3. **Evaluation Gate:** Evaluates model accuracy against a predefined 80% threshold.
4. **FastAPI Backend:** Provides an API for incident classification and intelligent guidance.
5. **Gemini API:** Generates summaries and troubleshooting recommendations.
6. **Security and Validation:** Uses API-key authentication, PII redaction before sending prompts, and response validation.
7. **Deployment:** The FastAPI application is hosted on Render.
8. **CI/CD:** GitHub Actions runs automated tests and a separate model evaluation workflow.

## 3. Technologies Used

- Python
- Scikit-learn
- Pandas
- FastAPI
- Google Gemini API
- GitHub Actions
- Render
- Pytest

## 4. Project Structure

```text
IT_Incident_AI_System/
│
├── .github/
│   └── workflows/
│       ├── tests.yml
│       └── model-deployment.yml
│
├── data/
│   └── incidents.csv
│
├── models/
│   ├── incident_classifier.joblib
│   └── evaluation.json
│
├── src/
│   ├── api.py
│   ├── compare_model.py
│   ├── create_dataset.py
│   ├── evaluate_model.py
│   ├── foundation_model.py
│   ├── incident_system.py
│   ├── predict.py
│   ├── test_gemini.py
│   ├── test_pii.py
│   ├── test_safety.py
│   └── train_model.py
│
├── tests/
├── architecture.md
├── technical_decision_note.md
├── README.md
├── requirements.txt
└── .gitignore
```

## 5. Installation and Setup

Clone the repository:

```bash
git clone https://github.com/SanduniJayasinghe/IT_Incident_AI_System.git
cd IT_Incident_AI_System
```

Create and activate a virtual environment:

```bash
python -m venv .venv
```

Windows:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file in the project root and configure:

```text
GEMINI_API_KEY=your_gemini_api_key
APP_ACCESS_KEY=your_application_access_key
```

Do not commit the `.env` file or expose API keys.

## 6. Model Training and Evaluation

Run the model training script:

```bash
python src/train_model.py
```

Run the evaluation script:

```bash
python src/evaluate_model.py
```

The evaluation gate uses an accuracy threshold of 80%. The current evaluation result is:

- Accuracy: 76.67%
- Required threshold: 80%
- Status: REJECTED

This demonstrates that a model below the required performance threshold is rejected.

## 7. Running the API Locally

Start the FastAPI application:

```bash
uvicorn src.api:app --reload
```

Open the Swagger interface:

```text
http://127.0.0.1:8000/docs
```

Use the API access key in the `x-api-key` header when accessing the protected inference endpoint.

## 8. Cloud Deployment

The FastAPI application is deployed using Render.

API documentation:

https://it-incident-ai-system.onrender.com/docs

The application uses environment variables to protect API credentials.

## 9. Security and Responsible AI

The system includes the following safeguards:

- API-key authentication for protected inference.
- Email addresses and phone numbers are redacted before prompts are sent to Gemini.
- Foundation Model responses are checked for expected structure and unsafe recommendations.
- A safe fallback message is returned when the Foundation Model service is unavailable.

## 10. Automated Workflows

Two GitHub Actions workflows are included:

- `tests.yml`: Runs automated project tests.
- `model-deployment.yml`: Runs the model evaluation gate and verifies the model artifact.

The model deployment workflow is a separate evaluation and artifact-verification pipeline; it does not currently deploy a newly approved model to Render.

## 11. Limitations

The current synthetic dataset contains 120 incident records. The model achieved 76.67% accuracy, which is below the required 80% threshold. Therefore, the current model is rejected by the evaluation gate.

The implementation includes model evaluation and artifact verification through GitHub Actions. However, a managed model registry, automated model approval, production model promotion and live rollback are not currently implemented.

The rollback procedure is documented as a proposed approach for future implementation.

## 12. Model Rollback Strategy

If a newly deployed model causes performance or prediction issues, the proposed rollback procedure is:

1. Identify the previously approved model version from the model version history.
2. Restore the previous approved model artifact.
3. Restart or redeploy the API application using the restored artifact.
4. Send a test incident through the authenticated API endpoint.
5. Verify that the API returns a valid incident category and response.
6. Review application logs to confirm that the restored model is functioning correctly.

The current implementation does not include an automated model registry or live rollback mechanism. This procedure describes the planned rollback approach and would require model version tracking and deployment automation to be implemented.

## 13. Code Attribution

The project was developed using Python and open-source machine learning and API libraries, including Scikit-learn, Pandas, FastAPI and Google GenAI.

The project-specific implementation includes the synthetic incident dataset, model training and evaluation scripts, API integration, Foundation Model integration, PII redaction, response validation, safety tests and GitHub Actions workflow configurations.

External libraries and frameworks are used according to their respective documentation and licences.

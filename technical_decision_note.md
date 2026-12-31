# Technical Decision Note

**Project:** AI-Powered IT Incident Classification and Intelligent Resolution System

## 1. Objective

The objective is to develop and deploy an AI-powered IT incident management system that automatically classifies IT support tickets and provides intelligent troubleshooting recommendations.

## 2. Technology Decisions

- **Python and Scikit-learn:** Selected to develop the custom incident classification model.
- **TF-IDF and LinearSVC:** Used to convert incident descriptions into numerical features and classify them into Network, Software, Access, and Hardware categories.
- **FastAPI:** Selected to expose the classification and guidance functionality through authenticated API endpoints.
- **Google Gemini API:** Integrated as a managed Foundation Model to generate incident summaries and troubleshooting recommendations.
- **Render:** Used to host the FastAPI application in the cloud.
- **GitHub Actions:** Used to automate software testing and model evaluation.

## 3. Model Evaluation Decision

An 80% accuracy threshold was selected as the minimum acceptance criterion.

The current model achieved 76.67% accuracy and was therefore rejected by the evaluation gate. This demonstrates that models failing the defined performance requirement should not proceed through the approval process.

## 4. Security and Responsible AI Decisions

The application uses API-key authentication to restrict access to inference endpoints. Email addresses and phone numbers are redacted before incident descriptions are sent to the Foundation Model.

Generated responses are validated for expected structure, length, and potentially unsafe recommendations. A safe fallback response is provided when the Foundation Model service is unavailable.

API credentials are stored as environment variables rather than committed to the source-code repository.

## 5. Deployment and Automation

The FastAPI application is deployed on Render. GitHub Actions provides automated testing and a separate model evaluation and artifact-verification workflow.

The current implementation does not include a managed model registry, automated production model promotion, or live rollback. These remain areas for future development.

## 6. Conclusion

The project demonstrates the integration of a custom Machine Learning model with a managed Foundation Model API, authenticated cloud inference, evaluation-based model rejection, and responsible AI safeguards. The implementation prioritises secure API access, output validation, and transparent reporting of model performance and deployment limitations.

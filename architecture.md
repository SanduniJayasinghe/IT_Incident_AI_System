# System Architecture

## AI-Powered IT Incident Classification and Intelligent Resolution System

```mermaid
flowchart TD
    A[IT Support User] --> B[FastAPI Application]
    B --> C{API Key Authentication}
    C -->|Invalid| D[401 Unauthorized]
    C -->|Valid| E[Incident Processing]

    E --> F[Custom ML Classification Model]
    F --> G[Incident Category]

    E --> H[PII Redaction]
    H --> I[Google Gemini Foundation Model API]
    I --> J[Response Validation and Safety Checks]

    J -->|Valid| K[Summary and Troubleshooting Guidance]
    J -->|Invalid or Unavailable| L[Safe Fallback Response]

    G --> M[Final API Response]
    K --> M
    L --> M

    N[Synthetic Incident Dataset] --> O[Model Training]
    O --> P[Model Evaluation Gate]
    P -->|Below 80%| Q[Reject Model]
    P -->|Meets 80%| R[Model Artifact]

    S[GitHub Repository] --> T[GitHub Actions]
    T --> U[Automated Tests]
    T --> P

    V[Render Cloud Hosting] --> B
```

## Architecture Description

1. **User Interface:** Users submit IT incident descriptions through the FastAPI Swagger interface.
2. **Authentication:** The API verifies the supplied application access key.
3. **Incident Classification:** The trained LinearSVC model predicts the incident category.
4. **PII Protection:** Email addresses and phone numbers are redacted from the text before it is sent to Gemini.
5. **Foundation Model Integration:** Gemini generates an incident summary and troubleshooting recommendations.
6. **Output Validation:** The generated response is checked for the required structure and potentially unsafe content.
7. **Failure Handling:** A safe fallback response is returned when the Foundation Model service is unavailable or its response cannot be used.
8. **Model Evaluation:** The training pipeline evaluates model accuracy against an 80% threshold.
9. **CI/CD:** GitHub Actions runs automated tests and a separate model evaluation workflow.
10. **Cloud Hosting:** Render hosts the FastAPI application.

## Deployment and Model Management Note

The current implementation includes automated model evaluation and model artifact verification. A managed model registry, automated approval process, production model replacement, and live rollback are not implemented. These are documented as limitations and future improvements.

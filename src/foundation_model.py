import os
import re
import json
from dotenv import load_dotenv
from google import genai

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

def redact_pii(text):
    text = re.sub(r'[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}', '[REDACTED_EMAIL]', text)
    text = re.sub(r'\b(?:\+?\d[\d\s()-]{7,}\d)\b', '[REDACTED_PHONE]', text)
    return text

def validate_response(data):
    if not isinstance(data, dict):
        return False

    if not isinstance(data.get("summary"), str):
        return False

    recommendations = data.get("recommendations")
    if not isinstance(recommendations, list) or not recommendations:
        return False

    if len(data["summary"]) > 500:
        return False

    if any(not isinstance(item, str) or len(item) > 250 for item in recommendations):
        return False

    blocked = ["disable security", "share your password", "bypass authentication"]
    content = (data["summary"] + " " + " ".join(recommendations)).lower()

    return not any(word in content for word in blocked)

def generate_guidance(ticket, category):
    safe_ticket = redact_pii(ticket)

    if not API_KEY:
        return {"error": "Gemini API key is not configured."}

    try:
        client = genai.Client(api_key=API_KEY)

        prompt = f"""
You are an IT support assistant.
Incident category: {category}
Incident description: {safe_ticket}

Return only valid JSON with:
- summary: a short incident summary
- recommendations: a list of up to three safe troubleshooting steps

Never request passwords, reveal secrets, bypass security,
or recommend actions that weaken security.
For risky actions, recommend contacting IT support.
"""

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )

        raw = response.text.strip()
        raw = re.sub(r"^```json\s*|\s*```$", "", raw)

        result = json.loads(raw)

        if not validate_response(result):
            return {"error": "Response failed safety validation."}

        return result

    except Exception:
        return {
            "error": "Foundation Model service is unavailable. "
                     "Please contact IT support or try again later."
        }

if __name__ == "__main__":
    ticket = "My office WiFi keeps disconnecting."
    result = generate_guidance(ticket, "Network")
    print(json.dumps(result, indent=4))

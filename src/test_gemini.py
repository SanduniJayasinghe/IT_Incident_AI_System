import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
key = os.getenv("GEMINI_API_KEY")

if not key or key == "PASTE_YOUR_API_KEY_HERE":
    print("API key is missing or still a placeholder.")
else:
    try:
        client = genai.Client(api_key=key)
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents="Reply with: Gemini connection successful"
        )
        print("Gemini connection successful!")
        print(response.text)
    except Exception as e:
        message = str(e).replace(key, "[API KEY HIDDEN]")
        print("Connection error:", type(e).__name__)
        print(message)

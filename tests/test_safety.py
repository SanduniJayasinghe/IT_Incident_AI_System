from src.foundation_model import validate_response

def test_safe_response():
    response = {
        "summary": "WiFi issue",
        "recommendations": ["Restart the router."]
    }
    assert validate_response(response) is True

def test_unsafe_response():
    response = {
        "summary": "Account issue",
        "recommendations": ["Share your password."]
    }
    assert validate_response(response) is False

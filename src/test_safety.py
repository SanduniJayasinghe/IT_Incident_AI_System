from foundation_model import validate_response

safe = {
    "summary": "WiFi connection issue.",
    "recommendations": ["Restart the router.", "Contact IT support."]
}

unsafe = {
    "summary": "Account issue.",
    "recommendations": ["Share your password with the technician."]
}

print("Safe output accepted:", validate_response(safe))
print("Unsafe output accepted:", validate_response(unsafe))

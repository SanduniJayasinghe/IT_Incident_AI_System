from foundation_model import redact_pii

ticket = "Contact John at john@gmail.com or call 0771234567 because WiFi is not working."

safe_ticket = redact_pii(ticket)

print("Original:", ticket)
print("After protection:", safe_ticket)

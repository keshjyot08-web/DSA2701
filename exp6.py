messages = ["Verify password urgently", "Hello student", "Send your OTP"]
words = ["urgent", "password", "otp"]

for m in messages:
    if any(w in m.lower() for w in words):
        print(m, "-> Phishing")
    else:
        print(m, "-> Safe") 

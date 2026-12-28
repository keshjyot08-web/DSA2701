questions = {
    "Share OTP?": "no",
    "Open unknown files?": "no",
    "Install updates?": "yes"
}
score = 0

for q, a in questions.items():
    if input(q).lower() == a:
        score += 1

print("Score:", score, "/", len(questions))

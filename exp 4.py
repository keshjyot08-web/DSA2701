policy = {
    "Length": True,
    "Uppercase": True,
    "Lowercase": True,
    "Digit": True,
    "Symbol": True
}
for a, b in policy.items():
    print(a, "PASS" if b else "FAIL")

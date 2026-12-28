files = ["notes.pdf", "photo.jpg", "virus.exe", "setup.bat"]
risky = [".exe", ".bat", ".cmd"]

for f in files:
    if any(f.endswith(x) for x in risky):
        print("Review requirid:", f)

import hashlib

a = hashlib.sha256(b"Hello").hexdigest()
b = hashlib.sha256(b"Hello World").hexdigest()

print("Integrity:", "MATCH" if a == b else "CHANGED")

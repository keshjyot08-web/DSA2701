def caesar(text, shift):
    result = ""
    for ch in text:
        if ch.isalpha():
            result += chr((ord(ch) - 65 + shift) % 26 + 65)
        else:
            result += ch
    return result

msg = "HELLO"
enc = caesar(msg, 3)

print("Encrypted:", enc)
print("Decrypted:", caesar(enc, -3))

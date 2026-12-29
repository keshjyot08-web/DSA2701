def vigenere(text, key, decrypt=False):
    result = ""
    for i, ch in enumerate(text):
        shift = ord(key[i % len(key)]) - 65
        if decrypt:
            shift = -shift
        result += chr((ord(ch) - 65 + shift) % 26 + 65)
    return result

msg = "HELLO"
key = "KEY"

enc = vigenere(msg, key)
print("Encrypted:", enc)
print("Decrypted:", vigenere(enc, key, True))

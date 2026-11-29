import hashlib

with open("vault.py", "rb") as f:
    file_bytes = f.read()

fingerprint = hashlib.sha256(file_bytes).hexdigest()
print("SHA-256:", fingerprint)

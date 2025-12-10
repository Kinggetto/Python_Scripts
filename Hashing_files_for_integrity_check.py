import hashlib

filename = "suspicious.exe"
with open(filename, "rb") as f:
    file_hash = hashlib.md5(f.read()).hexdigest()
print(f"MD5: {file_hash}")

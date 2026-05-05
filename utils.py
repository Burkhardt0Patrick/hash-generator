import hashlib
import bcrypt

def sha256_hash(text):
    return hashlib.sha256(text.encode()).hexdigest()

def verify_sha256(text, hashed):
    return sha256_hash(text) == hashed

def bcrypt_hash(text):
    salt = bcrypt.gensalt()
    return bcrypt.hashpw(text.encode(), salt)

def verify_bcrypt(text, hashed):
    return bcrypt.checkpw(text.encode(), hashed)


def save_hash(text, hashed):
    with open("hashes.txt", "a") as file:
        file.write(f"{text} | {hashed}\n")
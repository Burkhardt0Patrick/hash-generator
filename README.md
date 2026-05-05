# 🔐 Hash Generator API

Simple project built with Python and Flask that generates SHA-256 and bcrypt hashes via API and CLI.

---

## 🚀 Features

- Generate SHA-256 hashes
- Generate bcrypt hashes (secure passwords)
- Verify SHA-256 hashes
- CLI (terminal interface)
- REST API with Flask
- JSON responses

---

## 📦 Technologies

- Python 3
- Flask
- bcrypt
- hashlib

---

## 📡 API Endpoints

### 🔹 SHA256 Hash

**POST** `/sha256`

Request:
```json
{
  "text": "password123"
}
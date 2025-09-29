# 🔐 RaviHasher

A simple, secure command-line tool to **hash**, **verify**, **encrypt**, and **decrypt** passwords or secrets — built with Python using **Argon2** and **Fernet encryption**.

> ✅ Use this tool to securely hash passwords, verify them, or optionally encrypt and decrypt recoverable secrets using a symmetric key.

---

## ✨ Features

- 🔑 Secure password hashing using **Argon2id** (recommended algorithm)
- ✅ Password verification — checks if input matches stored hash
- 🔐 Symmetric encryption/decryption with **Fernet** (optional)
- ⚠️ Secure by design — no reverse hashing support
- 🧪 Interactive CLI for ease of use

---

## 🛠️ Installation

### 1. Clone the repo
```bash
git clone https://github.com/your-username/ravihasher.git
cd ravihasher
pip install -r requirements.txt

---
## Use
python ravihasher.py hash

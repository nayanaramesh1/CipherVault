# CipherVault

A secure Flask-based file encryption and tamper detection system using AES-256 and HMAC-SHA256. The project supports secure file encryption/decryption, integrity verification, password-based secure file sharing, entropy-based randomness analysis, and AI-assisted security evaluation.

---

# 🚀 Features

- AES-256 File Encryption
- Secure File Decryption
- HMAC-SHA256 Integrity Verification
- Tampering Detection
- Password-Based Key Generation
- Cross-System Secure File Sharing
- Entropy & Randomness Analysis
- AI-Assisted Security Evaluation
- Flask Web Interface

---

# 🔐 Security Workflow

```text
Original File
      ↓
AES Encryption
      ↓
Encrypted File (.enc)
      ↓
HMAC Generation
      ↓
Integrity Verification
      ↓
Secure Decryption
```

---

# 🧠 AI Security Analysis

The system performs automated security evaluation using:

- Entropy Analysis
- Randomness Evaluation
- Encryption Quality Assessment
- Tampering Detection Analysis

Example Output:

```text
Entropy: 7.92

• High entropy detected
• Encryption randomness is strong
• Integrity verification successful
• Pattern visibility is low
```

---

# 🛠️ Technologies Used

- Python
- Flask
- AES-256
- HMAC-SHA256
- PBKDF2
- HTML/CSS

---

# 📂 Project Structure

```text
CipherVault/
│
├── crypto_utils/
│   ├── aes_utils.py
│   ├── hmac_utils.py
│   ├── ai_analysis.py
│   └── file_handler.py
│
├── templates/
│   └── index.html
│
├── static/
│   └── style.css
│
├── encrypted/
├── decrypted/
├── uploads/
│
├── app.py
├── requirements.txt
└── README.md
```

---

# ⚙️ Installation

## 1️⃣ Clone Repository

```bash
git clone "https://github.com/nayanaramesh1/CipherVault.git"
cd CipherVault
```

---

## 2️⃣ Create Virtual Environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Linux / Mac

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4️⃣ Run Application

```bash
python app.py
```

---

## 5️⃣ Open Browser

```text
http://127.0.0.1:5000
```

---

# 🔑 How to Use

## Encrypt File

1. Upload file
2. Enter password
3. Encrypt file
4. Download `.enc` file
5. Copy generated HMAC

---

## Decrypt File

1. Upload `.enc` file
2. Enter same password
3. Paste HMAC
4. Verify integrity
5. Download decrypted file

---

# ⚠️ Tampering Detection

If:
- file contents are modified
- incorrect HMAC is provided
- wrong password is used

the system detects integrity failure and blocks decryption.

---

# 📊 Entropy Analysis

Entropy is used to evaluate ciphertext randomness.

Higher entropy values indicate:
- stronger encryption
- reduced pattern leakage
- improved confidentiality

---

# 📌 Future Enhancements

- User Authentication
- Cloud File Storage
- Database Logging
- AES Visualization Dashboard
- Secure Key Exchange
- Machine Learning-Based Threat Analysis

---

# 👨‍💻 Authors

Developed as a Cryptography & Network Security project using AES encryption, HMAC verification, and AI-assisted security analysis.

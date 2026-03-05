# 🛡️ Sentinel-Clear: Immutable Crypto Ledger

A highly secure, tamper-proof transaction auditing system built with **Python**, **Cryptography (SHA-256)**, and **MongoDB**.

This project demonstrates the core principles of an immutable ledger (similar to blockchain fundamentals). It ensures **Data Integrity** by generating a unique cryptographic fingerprint (hash) for every financial transaction. If a malicious actor bypasses the application and alters the database directly, the system can instantly detect the tampering during an audit.

---

## 🎯 Main Motive & What It's All About
*(Read this to quickly remember the project's purpose!)*

- **The Problem:** Traditional databases implicitly trust whoever has access. If an insider or hacker alters a database record directly, the application usually has no way of knowing the data was changed. You could lose millions without any alarms triggering.
- **The Solution:** This application calculates a **Secure Contextual Hash** of the exact transaction details (`sender`, `receiver`, `amount`, `timestamp`) *before* saving it. 
- **The Audit:** During routine audits, the system recalculates the hash of every database record. If the newly calculated hash doesn't match the original stored hash, the system flags the transaction as **Tampered / Hacked**.

<br>

## 🏗 Architecture

The system is designed as a lightweight, interactive command-line interface (CLI) application with three main components:

1. **The Interactive CLI (Python):** Collects transaction details and provides an easy-to-use menu to interact with the system (create, hack, audit).
2. **The Cryptographic Engine (SHA-256):** Acts as the security layer. It generates a digital fingerprint for every transaction, cementing its immutability.
3. **The Ledger (MongoDB Atlas):** Automatically records all transaction attempts along with their cryptographic hashes for persistent, cloud-based storage.

<br>

## 🚀 Quick Start (Local Setup)

Follow these simple steps to run the Crypto Ledger on your local machine.

### 1. Clone the Repository
```bash
git clone https://github.com/your-username/Crypto_Audit_Project.git
cd Crypto_Audit_Project
```

### 2. Create a Virtual Environment
```bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On macOS/Linux
python -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
You'll need `pymongo` (for database connection) and `python-dotenv` (for secure environment handling).
```bash
pip install -r requirements.txt
```

### 4. Configure Your Database URI
Run the application for the first time. It will automatically detect a missing environment file and generate a `.env` template for you:
```bash
python ledger_app.py
```
Open the newly created `.env` file and replace the placeholder with your actual **MongoDB Atlas Connection String**:
```env
MONGO_URL=mongodb+srv://<username>:<password>@cluster0.mongodb.net/
```

### 5. Start the Ledger
Run the script again to start the secure ledger system:
```bash
python ledger_app.py
```

<br>

## 💻 Usage & Features

Once running, the CLI will display the Main Menu with 4 options:

```text
============================================================
🔐 SENTINEL-CLEAR: IMMUTABLE CRYPTO LEDGER 🔐
============================================================

Main Menu:
1. Create New Transaction (Normal Flow)
2. Simulate Database Hack (Insider Threat)
3. Run System Audit (Detect Tampering)
4. Exit
```

### 📝 1. Create a Transaction
Records a legitimate transfer (e.g., Alice to Bob, ₹5000). The system generates the `secure_hash` and safely saves both the raw data and the hash to MongoDB.

### 😈 2. Simulate Insider Threat (Hack)
Allows you to act as a malicious hacker. You input a valid Transaction ID and maliciously alter the amount directly in MongoDB—**bypassing** the cryptographic engine and without updating the security hash.

### 🔍 3. Run Nightly Integrity Audit
The engine loops through all transactions in the database, recalculates their hashes based on the current (potentially tampered) data, and compares them with the stored hashes. **Any tampered records are immediately exposed and flagged.**

<br>

## 🛠 Tech Stack Details

- **Language:** Python 3.x
- **Cryptography:** Standard Python `hashlib` (SHA-256 for secure hashing)
- **Database:** [MongoDB Atlas](https://www.mongodb.com/atlas/database) (NoSQL Cloud Database)
- **Database Driver:** `pymongo` 4.6.0
- **Environment Management:** `python-dotenv` (Secure MongoDB URI handling)

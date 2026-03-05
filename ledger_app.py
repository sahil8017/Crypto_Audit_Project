import os
import hashlib
import json
import time
from pymongo import MongoClient
from dotenv import load_dotenv

# ==========================================
# 1. AUTO-SETUP: .env FILE
# ==========================================
ENV_FILE = ".env"
if not os.path.exists(ENV_FILE):
    with open(ENV_FILE, "w") as f:
        f.write("MONGO_URL=your_mongodb_atlas_uri_here\n")
    print(f"⚠️ Notice: A new '{ENV_FILE}' file has been created.")
    print("👉 Please open the '.env' file, paste your MongoDB Atlas Connection String, and run this script again.")
    exit()

load_dotenv()
MONGO_URL = os.getenv("MONGO_URL")

if not MONGO_URL or MONGO_URL == "your_mongodb_atlas_uri_here":
    print("🚨 ERROR: MongoDB URI is missing! Please add your real URI inside the '.env' file.")
    exit()

# ==========================================
# 2. DATABASE CONFIGURATION
# ==========================================
try:
    client = MongoClient(MONGO_URL, serverSelectionTimeoutMS=5000)
    db = client["sentinel_core"]
    ledger = db["audit_logs"]
    # Ping to check connection
    client.admin.command('ping')
except Exception as e:
    print(f"🚨 Failed to connect to MongoDB. Check your URI and internet connection.\nError: {e}")
    exit()

# ==========================================
# 3. CORE CRYPTO FUNCTIONS
# ==========================================
def generate_secure_hash(transaction_data):
    """Generates a SHA-256 hash. Ignores MongoDB's _id and existing hash."""
    clean_data = transaction_data.copy()
    if "_id" in clean_data:
        del clean_data["_id"]
    if "secure_hash" in clean_data:
        del clean_data["secure_hash"]
        
    data_string = json.dumps(clean_data, sort_keys=True)
    return hashlib.sha256(data_string.encode()).hexdigest()

def create_transaction():
    print("\n--- 📝 CREATE NEW TRANSACTION ---")
    sender = input("Sender Name: ")
    receiver = input("Receiver Name: ")
    amount = float(input("Amount (₹): "))
    
    txn_id = f"TXN_{int(time.time())}"
    
    transaction = {
        "txn_id": txn_id,
        "sender": sender,
        "receiver": receiver,
        "amount": amount,
        "timestamp": int(time.time())
    }
    
    # Generate Digital Fingerprint BEFORE saving
    txn_hash = generate_secure_hash(transaction)
    transaction["secure_hash"] = txn_hash
    
    ledger.insert_one(transaction)
    print(f"\n✅ SUCCESS: Transaction {txn_id} saved to MongoDB!")
    print(f"🔗 Secure Hash: {txn_hash}")

def simulate_hack():
    print("\n--- 😈 SIMULATE INSIDER THREAT ---")
    txn_id = input("Enter the TXN_ID you want to hack (e.g., TXN_1700000000): ")
    
    record = ledger.find_one({"txn_id": txn_id})
    if not record:
        print("❌ Transaction not found in database!")
        return
        
    print(f"Current Amount: ₹{record['amount']}")
    new_amount = float(input("Enter new fraudulent amount (₹): "))
    
    # Hacker updates the database directly, bypassing our hash function
    ledger.update_one({"txn_id": txn_id}, {"$set": {"amount": new_amount}})
    print(f"\n😈 HACK SUCCESSFUL: Amount changed to ₹{new_amount} without updating the hash!")

def run_audit():
    print("\n--- 🔍 RUNNING NIGHTLY INTEGRITY AUDIT ---")
    records = ledger.find()
    safe_count = 0
    tampered_count = 0
    
    for record in records:
        stored_hash = record.get("secure_hash", "")
        recalculated_hash = generate_secure_hash(record)
        
        if stored_hash == recalculated_hash:
            safe_count += 1
        else:
            tampered_count += 1
            print(f"\n🚨 TAMPERING DETECTED IN: {record['txn_id']} 🚨")
            print(f"   Stored Hash  : {stored_hash}")
            print(f"   Current Hash : {recalculated_hash}")
            print(f"   Compromised Data: {record}")
            
    print("\n📊 --- AUDIT SUMMARY ---")
    print(f"Total Records Checked : {safe_count + tampered_count}")
    print(f"✅ Safe Records       : {safe_count}")
    print(f"❌ Tampered Records   : {tampered_count}")

# ==========================================
# 4. THE INTERACTIVE CLI
# ==========================================
def run_project():
    print("="*60)
    print("🔐 SENTINEL-CLEAR: IMMUTABLE CRYPTO LEDGER 🔐")
    print("="*60)

    while True:
        print("\nMain Menu:")
        print("1. Create New Transaction (Normal Flow)")
        print("2. Simulate Database Hack (Insider Threat)")
        print("3. Run System Audit (Detect Tampering)")
        print("4. Exit")
        
        choice = input("Select an option (1-4): ")
        
        if choice == '1':
            create_transaction()
        elif choice == '2':
            simulate_hack()
        elif choice == '3':
            run_audit()
        elif choice == '4':
            print("Shutting down the Ledger... Goodbye!")
            break
        else:
            print("❌ Invalid choice. Please select 1, 2, 3, or 4.")

if __name__ == "__main__":
    run_project()
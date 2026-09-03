import os
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

MONGODB_URI = os.getenv("MONGODB_URI")
DB_NAME = os.getenv("DB_NAME", "UPSC_DB")

client = None
db = None
users_col = None
log_col = None
reg_col = None

def CONNECT():
    global client, db, users_col, log_col, reg_col
    try:
        client = MongoClient(MONGODB_URI)
        db = client[DB_NAME]
        users_col = db["LOG_DETAILS"]
        log_col = db["LOG"]
        reg_col = db["REGISTRATION_DETAILS"]

        # Ensure unique index constraints (replacing MySQL Primary Keys)
        users_col.create_index("id", unique=True)
        reg_col.create_index("adm_no", unique=True)

        # Seed default ADMIN if not present
        if users_col.count_documents({"id": "admin"}) == 0:
            users_col.insert_one({"id": "admin", "pw": "admin"})

        print("Connected to MongoDB Atlas successfully.")
    except Exception as e:
        print("Database connection error:", e)

def DISCONNECT():
    global client
    if client:
        client.close()
        print("Database connection closed.")

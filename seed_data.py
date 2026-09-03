import os
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

MONGODB_URI = os.getenv("MONGODB_URI")
DB_NAME = os.getenv("DB_NAME", "UPSC_DB")

def seed_database():
    try:
        client = MongoClient(MONGODB_URI)
        db = client[DB_NAME]
        
        users_col = db["LOG_DETAILS"]
        reg_col = db["REGISTRATION_DETAILS"]
        log_col = db["LOG"]

        # Ensure index constraints
        users_col.create_index("id", unique=True)
        reg_col.create_index("adm_no", unique=True)

        # 1. Seed Users (admin, adi, plus 3 distinct users)
        users_data = [
            {"id": "admin", "pw": "admin"},
            {"id": "adi", "pw": "aditya"},
            {"id": "rahul", "pw": "rahul123"},
            {"id": "priya", "pw": "priya2024"},
            {"id": "vikram", "pw": "vikrampass"}
        ]

        for user in users_data:
            users_col.update_one(
                {"id": user["id"]},
                {"$set": user},
                upsert=True
            )
        print("Users seeded successfully.")

        # 2. Seed Dummy Registration Entries
        dummy_registrations = [
            {
                "adm_no": "1001",
                "name": "rahul sharma",
                "gender": "m",
                "examination": "nda",
                "year": "2024",
                "dob": "15.aug.2003",
                "edu_qualification": "12th passed",
                "father_name": "ramesh sharma",
                "mother_name": "sunita sharma",
                "nationality": "indian",
                "phone_no": "9876543210",
                "mobile_no": "9876543210",
                "aadhar_no": "000011112222",
                "marital_status": "u",
                "community": "gen",
                "minority": "n",
                "address_l1": "house no 12",
                "address_l2": "sector 4",
                "address_l3": "civil lines",
                "district": "raipur",
                "state": "chhattisgarh",
                "pin": "492001",
                "mil_student": "n",
                "mil_son": "n",
                "cpss_pabt": "n",
                "preference": "ia,iaf,in"
            },
            {
                "adm_no": "1002",
                "name": "priya verma",
                "gender": "f",
                "examination": "cds",
                "year": "2024",
                "dob": "20.dec.2002",
                "edu_qualification": "b.tech graduate",
                "father_name": "anil verma",
                "mother_name": "kavita verma",
                "nationality": "indian",
                "phone_no": "9123456780",
                "mobile_no": "9123456780",
                "aadhar_no": "333344445555",
                "marital_status": "u",
                "community": "obc",
                "minority": "n",
                "address_l1": "flat 201",
                "address_l2": "green valley",
                "address_l3": "shankar nagar",
                "district": "raipur",
                "state": "chhattisgarh",
                "pin": "492007",
                "mil_student": "n",
                "mil_son": "y",
                "cpss_pabt": "n",
                "preference": "iaf,ia,in"
            },
            {
                "adm_no": "1003",
                "name": "vikram singh",
                "gender": "m",
                "examination": "nda",
                "year": "2024",
                "dob": "05.jul.2004",
                "edu_qualification": "12th appearing",
                "father_name": "suresh singh",
                "mother_name": "rekha singh",
                "nationality": "indian",
                "phone_no": "9988776655",
                "mobile_no": "9988776655",
                "aadhar_no": "555566667777",
                "marital_status": "u",
                "community": "gen",
                "minority": "n",
                "address_l1": "plot 45",
                "address_l2": "near station",
                "address_l3": "pandri",
                "district": "raipur",
                "state": "chhattisgarh",
                "pin": "492004",
                "mil_student": "y",
                "mil_son": "y",
                "cpss_pabt": "n",
                "preference": "ia,in,iaf"
            }
        ]

        for reg in dummy_registrations:
            reg_col.update_one(
                {"adm_no": reg["adm_no"]},
                {"$set": reg},
                upsert=True
            )
        print("Registration entries seeded successfully.")

        # 3. Seed Initial Log Entry
        if log_col.count_documents({}) == 0:
            log_col.insert_one({
                "s_no": "1",
                "date_time": "system initialization",
                "user": "system",
                "added": "['1001', '1002', '1003']",
                "removed": "[]",
                "modified": "[]"
            })
            print("Initial log entry created.")

        client.close()
        print("\nAll dummy data inserted successfully into MongoDB Atlas!")

    except Exception as e:
        print("Seeding error:", e)

if __name__ == "__main__":
    seed_database()

import db_connection as DB_C
import Log_Creator as L_C

def FETCH_REG_DATA():
    return [doc["adm_no"] for doc in DB_C.reg_col.find({}, {"adm_no": 1})]

def PRINT_ADM():
    records = FETCH_REG_DATA()
    if not records:
        print("List of Entries (Admission No) : [None Found]")
        return
    print("List of Entries (Admission No) : \n '", end='')
    print("', '".join(records) + "'")

def VIEW():
    srh_d = input("Enter Adm No to View it's Details : ").strip().lower()
    doc = DB_C.reg_col.find_one({"adm_no": srh_d})
    if doc:
        print(
            f"\n Admission No : {doc.get('adm_no')}"
            f"\n Name of Candidate : {doc.get('name')}"
            f"\n Gender : {doc.get('gender')}"
            f"\n Name of Examination : {doc.get('examination')}"
            f"\n Year of Examination : {doc.get('year')}"
            f"\n Date of Birth: {doc.get('dob')}"
            f"\n Education Qualification : {doc.get('edu_qualification')}"
            f"\n Father's Name : {doc.get('father_name')}"
            f"\n Mother's Name : {doc.get('mother_name')}"
            f"\n Nationality : {doc.get('nationality')}"
            f"\n Phone NO. : {doc.get('phone_no')}"
            f"\n Mobile No. : {doc.get('mobile_no')}"
            f"\n Aadhar No. : [Aadhaar Redacted]"
            f"\n Marital Status : {doc.get('marital_status')}"
            f"\n Community : {doc.get('community')}"
            f"\n Minority : {doc.get('minority')}"
            f"\n Address : \n\t{doc.get('address_l1')},\n\t{doc.get('address_l2')},\n\t{doc.get('address_l3')}"
            f"\n District : {doc.get('district')}"
            f"\n State : {doc.get('state')}"
            f"\n Area Pin Code: {doc.get('pin')}"
            f"\n Studying in Sainik / Military School : {doc.get('mil_student')}"
            f"\n Son of Military Personal : {doc.get('mil_son')}"
            f"\n Failed in CPSS/PABT : {doc.get('cpss_pabt')}"
            f"\n Preference : {doc.get('preference')}"
        )
    else:
        print(f"No Data Found for '{srh_d}'")

def MODIFY():
    ch_d = input("Enter Adm No to Change it's Details : ").strip().lower()
    doc = DB_C.reg_col.find_one({"adm_no": ch_d})
    if not doc:
        print(f"No Data Found for '{ch_d}'")
        return

    fields = {
        '1': ('name', "Name of Candidate : ", 50),
        '2': ('gender', "Gender (M/F): ", 1),
        '3': ('examination', "Name of Examination : ", 50),
        '4': ('year', "Year of Examination : ", 4),
        '5': ('dob', "Date of Birth (DD.MMM.YYYY): ", 11),
        '6': ('edu_qualification', "Education Qualification : ", 100),
        '7': ('father_name', "Father's Name : ", 50),
        '8': ('mother_name', "Mother's Name : ", 50),
        '9': ('nationality', "Nationality : ", 10),
        '10': ('phone_no', "Phone NO. : ", 10),
        '11': ('mobile_no', "Mobile No. : ", 10),
        '12': ('aadhar_no', "Aadhar No. : ", 12),
        '13': ('marital_status', "Marital Status (M/U): ", 1),
        '14': ('community', "Community (GEN/OBC/ST/SC): ", 3),
        '15': ('minority', "Minority (Y/N): ", 1),
        '16': ('address_l1', "Address (Line 1): ", 25),
        '17': ('address_l2', "Address (Line 2): ", 25),
        '18': ('address_l3', "Address (Line 3): ", 25),
        '19': ('district', "District : ", 25),
        '20': ('state', "State : ", 25),
        '21': ('pin', "Area Pin Code : ", 6),
        '22': ('mil_student', "Studying in Sainik / Military School (Y/N): ", 1),
        '23': ('mil_son', "Son of Military Personal (Y/N): ", 1),
        '24': ('cpss_pabt', "Failed in CPSS/PABT (Y/N): ", 1),
        '25': ('preference', "Preference (CH1,CH2,CH3): ", 25),
    }

    print("\n Select the Operation :")
    for k, v in fields.items():
        print(f"\t {k}. {v[0].replace('_', ' ').title()}")

    ch = input("What do you Want to Change : ").strip()
    if ch in fields:
        field_key, prompt_text, max_len = fields[ch]
        val = input(prompt_text).replace(' ', '').lower()[:max_len]
        DB_C.reg_col.update_one({"adm_no": ch_d}, {"$set": {field_key: val}})
        L_C.MODIFY.append([ch_d, field_key.upper()])
        print("Details Updated Successfully")
    else:
        print("Invalid Input! Try Again ...")

def ADD():
    print("####### UPSC REGISTRATION #######\n")
    adm_no = input("Enter the 4-Digit Admission No of the Candidate : ").replace(' ', '').lower()[-4:]

    if DB_C.reg_col.find_one({"adm_no": adm_no}):
        print(f"Details for '{adm_no}' are Already Entered!!!")
        return

    print("Enter the Following Details :")
    data = {
        "adm_no": adm_no,
        "name": input("Name of Candidate : ").replace(' ', '').lower()[:50],
        "gender": input("Gender (M/F): ").replace(' ', '').lower()[:1],
        "examination": input("Name of Examination : ").replace(' ', '').lower()[:50],
        "year": input("Year of Examination : ").replace(' ', '').lower()[:4],
        "dob": input("Date of Birth (DD.MMM.YYYY): ").replace(' ', '').lower()[:11],
        "edu_qualification": input("Education Qualification : ").replace(' ', '').lower()[:100],
        "father_name": input("Father's Name : ").replace(' ', '').lower()[:50],
        "mother_name": input("Mother's Name : ").replace(' ', '').lower()[:50],
        "nationality": input("Nationality : ").replace(' ', '').lower()[:10],
        "phone_no": input("Phone NO. : ").replace(' ', '').lower()[:10],
        "mobile_no": input("Mobile No. : ").replace(' ', '').lower()[:10],
        "aadhar_no": input("Aadhar No. : ").replace(' ', '').lower()[:12],
        "marital_status": input("Marital Status (M/U): ").replace(' ', '').lower()[:1],
        "community": input("Community (GEN/OBC/ST/SC): ").replace(' ', '').lower()[:3],
        "minority": input("Minority (Y/N): ").replace(' ', '').lower()[:1],
        "address_l1": input("Address (Line 1): ").replace(' ', '').lower()[:25],
        "address_l2": input("Address (Line 2): ").replace(' ', '').lower()[:25],
        "address_l3": input("Address (Line 3): ").replace(' ', '').lower()[:25],
        "district": input("District : ").replace(' ', '').lower()[:25],
        "state": input("State : ").replace(' ', '').lower()[:25],
        "pin": input("Area Pin Code : ").replace(' ', '').lower()[:6],
        "mil_student": input("Studying in Sainik / Military School (Y/N): ").replace(' ', '').lower()[:1],
        "mil_son": input("Son of Military Personal (Y/N): ").replace(' ', '').lower()[:1],
        "cpss_pabt": input("Failed in CPSS/PABT (Y/N): ").replace(' ', '').lower()[:1],
        "preference": input("Preference (CH1,CH2,CH3): ").replace(' ', '').lower()[:25],
    }

    DB_C.reg_col.insert_one(data)
    L_C.ADD.append(adm_no)
    print("All Details Added Successfully")

def REMOVE():
    srh_id = input("Enter Admission No. to Remove : ").strip().lower()
    doc = DB_C.reg_col.find_one({"adm_no": srh_id})
    if doc:
        confirm = input(f"Do you Want to Remove '{srh_id}' (Y/N): ").strip()
        if confirm and confirm[0].upper() == 'Y':
            DB_C.reg_col.delete_one({"adm_no": srh_id})
            L_C.REMOVE.append(srh_id)
            print("Data Removed Successfully")
        else:
            print("No Data Removed")
    else:
        print(f"No Data Found for '{srh_id}'")

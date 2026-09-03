import db_connection as DB_C

def FETCH_LOG_DATA():
    return [doc["id"] for doc in DB_C.users_col.find({}, {"id": 1})]

def PRINT_ID():
    ids = FETCH_LOG_DATA()
    print("List of Users : \n '", end='')
    print("', '".join(ids) + "'")

def VIEW_USER():
    srh_id = input("Enter ID to View it's Details: ").strip().lower()
    user = DB_C.users_col.find_one({"id": srh_id})
    if user:
        print(f"\n User ID : {user['id']}\n PASSWORD : {user['pw']}")
    else:
        print(f"This UserName ('{srh_id}') doesn't Exist! Try Again ...")

def CHANGE_PW():
    srh_id = input("Enter ID to Change Password : ").strip().lower()
    user = DB_C.users_col.find_one({"id": srh_id})
    if not user:
        print(f"This UserName ('{srh_id}') doesn't Exist! Try Again ...")
        return

    while True:
        n_pass = input("Enter New Password (min length = 6): ").strip().lower()
        if len(n_pass) < 6:
            print("Minimum Password Length is 6 Characters! Try Another Password ...")
        else:
            re_pass = input("Re-Enter the Password : ").strip().lower()
            if n_pass != re_pass:
                print("Passwords do not Match! Try Again ...")
            else:
                DB_C.users_col.update_one({"id": srh_id}, {"$set": {"pw": n_pass}})
                print("Password Updated Successfully")
                break

def ADD_USER():
    print("All the Details are Case Insensitive")
    while True:
        user_id = input("Enter the UserName : ").strip().lower()
        if DB_C.users_col.find_one({"id": user_id}):
            print("This UserName is Already Taken! Try Another One")
        else:
            break

    while True:
        pass_val = input("Enter the Password (min length = 6): ").strip().lower()
        if len(pass_val) < 6:
            print("Minimum Password Length is 6 Characters! Try Another Password ...")
        else:
            re_pass = input("Re-Enter the Password : ").strip().lower()
            if pass_val != re_pass:
                print("Passwords do not Match! Try Again ...")
            else:
                break

    DB_C.users_col.insert_one({"id": user_id, "pw": pass_val})
    print("User Added Successfully")

def REMOVE_USER():
    srh_id = input("Enter ID to Remove : ").strip().lower()
    if srh_id == 'admin':
        print("'ADMIN' Can't be Removed !!!")
        return

    user = DB_C.users_col.find_one({"id": srh_id})
    if user:
        confirm = input(f"Do you Want to Remove '{srh_id}' (Y/N): ").strip()
        if confirm and confirm[0].upper() == 'Y':
            DB_C.users_col.delete_one({"id": srh_id})
            print("Data Removed Successfully")
        else:
            print("No Data Removed")
    else:
        print(f"This UserName ('{srh_id}') doesn't Exist! Try Again ...")

def VIEW_LOG():
    logs = list(DB_C.log_col.find().sort("s_no", -1))
    for log in logs:
        print(f"{log.get('s_no')}: {log.get('date_time')}: {log.get('user')}")

    ch_dv = input("Enter S. No. to View Details : ").strip()
    log_doc = DB_C.log_col.find_one({"s_no": ch_dv})
    if log_doc:
        print(f"\n\t S.No.            : {log_doc.get('s_no')}"
              f"\n\t Date & Time     : {log_doc.get('date_time')}"
              f"\n\t UserName        : {log_doc.get('user')}"
              f"\n\t Details Added   : {log_doc.get('added')}"
              f"\n\t Details Removed : {log_doc.get('removed')}"
              f"\n\t Details Modified: {log_doc.get('modified')}")
    else:
        print(f"No Data Found for '{ch_dv}' !!! Try Again ...")

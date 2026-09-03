import db_connection as DB_C
import Log_Creator as L_C

def ADMIN_LOGIN():
    admin = DB_C.users_col.find_one({"id": "admin"})
    admin_pw = admin["pw"] if admin else "admin"

    pass_in = input("Enter ADMIN Password (Hit Enter to Exit): ").strip().lower()
    if pass_in == "":
        return 'EXIT'
    elif pass_in == admin_pw:
        print("Logging In ...")
        return 'TRUE'
    else:
        print("Incorrect Password !!!")
        return 'FALSE'

def USER_LOGIN():
    user_id = input("Enter User ID (Hit Enter to Exit): ").strip().lower()
    if user_id == "":
        return 'EXIT'

    user = DB_C.users_col.find_one({"id": user_id})
    if user:
        pass_in = input("Enter Password (Hit Enter to Exit): ").strip().lower()
        if pass_in == "":
            return 'EXIT'
        elif pass_in == user["pw"]:
            print("Logging In ...")
            L_C.USER = user_id
            return 'TRUE'
        else:
            print("Incorrect Password !!! Contact your Administrator if you forgot your password.")
            return 'FALSE'
    else:
        print(f"This UserName ('{user_id}') doesn't Exist! Try Again ...")
        return 'FALSE'

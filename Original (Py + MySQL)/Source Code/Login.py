from Main_Project import *


# noinspection PyGlobalUndefined
def FETCH_LOG_DATA():
    global LOG_DATA
    I.SQL_C.CR.execute('select * from LOG_DETAILS')
    LOG_DATA = I.SQL_C.CR.fetchall()


# noinspection PyGlobalUndefined
def ADMIN_LOGIN():
    global LOG_DATA
    L_ID,L_PW, = [],[]
    for DATA in LOG_DATA:
        L_ID.append(str(DATA[0]).lower())
        L_PW.append(str(DATA[1]).lower())
    PASS = input("Enter ADMIN Password (Hit Enter to Exit):  ").lower()
    if PASS == '':
        return 'EXIT'
    elif PASS == L_PW[L_ID.index('ADMIN'.lower())]:
        print("Logging In ...")
        return 'TRUE'
    else:
        print("Incorrect Password !!!")


# noinspection PyGlobalUndefined
def USER_LOGIN():
    global LOG_DATA
    L_ID,L_PW,L_MAIL = [],[],[]
    for DATA in LOG_DATA:
        L_ID.append(str(DATA[0]).lower())
        L_PW.append(str(DATA[1]).lower())
        L_MAIL.append(DATA[1])
    print()
    USER = input("Enter User ID (Hit Enter to Exit):  ").lower()
    if USER == '':
        return 'EXIT'
    if USER in L_ID:
        PASS = input("Enter Password (Hit Enter if Forgot Password):  ").lower()
        if PASS == L_PW[L_ID.index(USER)]:
            print("Logging In ...")
            I.L_C.USER = USER
            return 'TRUE'
        elif PASS == '':
            if L_MAIL[L_ID.index(USER)] is not None:
                return 'FORGOT PW'
            else:
                print("No E-Mail Associated with this Account. Contact your Administrator to Reset the Password !!!")
        else:
            print("Incorrect Password !!!")
    else:
        print("This UserName ('%s') doesn't Exist !  Try Again ..." %USER)

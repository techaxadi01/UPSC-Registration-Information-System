from Main_Project import *


# noinspection PyGlobalUndefined
def FETCH_LOG_DATA():
    global L_ID
    L_ID = []
    I.SQL_C.CR.execute('select ID from LOG_DETAILS')
    LOG_DATA = I.SQL_C.CR.fetchall()
    for DATA in LOG_DATA:
        L_ID.append(str(DATA[0]).lower())


# noinspection PyGlobalUndefined
def PRINT_ID():
    global L_ID
    print("List of Users : \n  ",'\'',end='')
    for DATA in L_ID:
        if L_ID.index(DATA) != len(L_ID) - 1:
            print(DATA,',  ',end='')
        else:
            print(DATA + '\'')


# noinspection PyGlobalUndefined
def VIEW_USER():
    global L_ID
    SRH_ID = input("Enter ID to View it's Details :  ").lower()
    if SRH_ID in L_ID:
        I.SQL_C.CR.execute('select * from LOG_DETAILS where ID = \'%s\'' %SRH_ID)
        ID_DETAIL = I.SQL_C.CR.fetchone()
        if ID_DETAIL[2] is not None:
            print("\n"
                  "\n User ID :  %s"
                  "\n PASSWORD :  %s"
                  "\n E-Mail :  %s"
                  %(ID_DETAIL[0].lower(),ID_DETAIL[1].lower(),ID_DETAIL[2].lower()))
        else:
            print("\n"
                  "\n User ID :  %s"
                  "\n PASSWORD :  %s"
                  "\n E-Mail :  %s"
                  % (ID_DETAIL[0].lower(),ID_DETAIL[1].lower(),''))
    else:
        print("This UserName ('%s') doesn't Exist !  Try Again ..." %SRH_ID)


# noinspection PyGlobalUndefined
def CHANGE_PW_MAIL():
    global L_ID
    SRH_ID = input("Enter ID to Change it's Details :  ").lower()
    if SRH_ID in L_ID:
        print("\n Select the Operation :"
              "\n\t 1. Change Password"
              "\n\t 2. Change E-Mail")
        CH = input("What do you Want to Change :  ")
        print()
        if CH == '1':
            while True:
                N_PASS = input("Enter New Password (min length = 6):  ").lower()
                if len(N_PASS) < 6:
                    print("Minimum Password Length is 6 Characters !!!  Try Another Password ...")
                else:
                    RE_PASS = input("Re-Enter he Password :  ").lower()
                    if N_PASS != RE_PASS:
                        print("Passwords doesn't Match !!!  Try Again ...")
                    else:
                        break
            I.SQL_C.CR.execute('update LOG_DETAILS set PW = \'%s\' where ID = \'%s\'' %(N_PASS,SRH_ID))
            print("Details Updated Successfully")
        elif CH == '2':
            while True:
                N_MAIL = input("Enter your Mail-id (optional- for Recovery) :  ").lower()
                if '@' in N_MAIL or N_MAIL == '':
                    break
                else:
                    print("Invalid E-Mail ...")
            if N_MAIL != '':
                I.SQL_C.CR.execute('update LOG_DETAILS set MAIL = \'%s\' where ID = \'%s\'' %(N_MAIL,SRH_ID))
            else:
                I.SQL_C.CR.execute('update LOG_DETAILS set MAIL = NULL where ID = \'%s\'' %SRH_ID)
            print("Details Updated Successfully")
        else:
            print("Invalid Input !!! Try Again ...")
    else:
        print("This UserName ('%s') doesn't Exist !  Try Again ..." %SRH_ID)


# noinspection PyGlobalUndefined
def ADD_USER():
    global L_ID
    print("All the Details are Case Insensitive")
    while True:
        USER = input("Enter the UserName :  ").lower()
        if USER in L_ID:
            print("This UserName is Already Taken !!!  Try Another One")
        else:
            break
    while True:
        PASS = input("Enter the Password (min length = 6):  ").lower()
        if len(PASS) < 6:
            print("Minimum Password Length is 6 Characters !!!  Try Another Password ...")
        else:
            RE_PASS = input("Re-Enter he Password :  ").lower()
            if PASS != RE_PASS:
                print("Passwords doesn't Match !!!  Try Again ...")
            else:
                break
    while True:
        MAIL = input("Enter your Mail-id (optional- for Recovery) :  ").lower()
        if '@' in MAIL or MAIL == '':
            break
        else:
            print("Invalid E-Mail ...")
    if MAIL != '':
        I.SQL_C.CR.execute('insert into LOG_DETAILS values ("%s","%s","%s")' %(USER,PASS,MAIL))
    else:
        I.SQL_C.CR.execute('insert into LOG_DETAILS (ID,PW) values ("%s","%s")' % (USER,PASS))
    print("Data Inserted Successfully")


# noinspection PyGlobalUndefined
def REMOVE_USER():
    global L_ID
    SRH_ID = input("Enter ID to Remove :  ").lower()
    if SRH_ID != 'ADMIN'.lower():
        if SRH_ID in L_ID:
            CONFIRM = input("Do you Want to Remove '%s' (Y/N):  " %SRH_ID)
            if CONFIRM[0].upper() == 'Y':
                I.SQL_C.CR.execute('delete from LOG_DETAILS where ID = \'%s\'' %SRH_ID)
                print("Data Removed Successfully")
            else:
                print("No Data Removed")
        else:
            print("This UserName ('%s') doesn't Exist !  Try Again ..." %SRH_ID)
    else:
        print("'ADMIN' Can't be Removed !!!")


# noinspection PyGlobalUndefined
def VIEW_LOG():
    I.SQL_C.CR.execute('select S_NO,DATE_TIME,USER from LOG order by S_NO desc')
    L_LOG = I.SQL_C.CR.fetchall()
    L_SNO = []
    for LOG in L_LOG:
        print("%s : %s :   %s" %(str(LOG[0]).lower(),str(LOG[1]).lower(),str(LOG[2]).lower()))
        L_SNO.append(str(LOG[0]))
    CH_DV = input("Enter S. No. to View Details :  ")
    if CH_DV in L_SNO:
        I.SQL_C.CR.execute('select * from LOG where S_NO = \'%s\'' %CH_DV)
        LOG_DV = I.SQL_C.CR.fetchone()
        print("\n"
              "\n\t S.No.             :  %s"
              "\n\t Date & Time       :  %s"
              "\n\t UserName          :  %s"
              "\n\t Details Added     :  %s"
              "\n\t Details Removed   :  %s"
              "\n\t Details Modified  :  %s"
              %(str(LOG_DV[0]),str(LOG_DV[1]),str(LOG_DV[2]),str(LOG_DV[3]),str(LOG_DV[4]),str(LOG_DV[5])))
    else:
        print("No Data Found for '%s' !!!   Try Again ..." %CH_DV)


# noinspection PyGlobalUndefined
def CUSTOM_SQL():
    while True:
        COM = input("\n Enter the Command (Hit Enter to Exit): \n\t")
        if COM == '':
            break
        if ';' in COM:
            COM = COM.replace(';','')
        try:
            I.SQL_C.CR.execute(COM)
            try:
                print(I.SQL_C.CR.fetchall())
            except Exception:
                print("Command Executed")
            input("\n\t Hit Enter to Continue")
        except Exception as EXC_COM:
            print("An Error Occurred !!!"
                  "\n Enter 'Show' to View Error"
                  "\n Hit Enter to Continue")
            if input().upper() == 'SHOW':
                print(EXC_COM)
                input("\n\t Hit Enter to Continue")
        I.S(3)
        I.OS.system('cls')

from Main_Project import *


# noinspection PyGlobalUndefined
def SEND_MAIL():
    L_ID,L_MAIL = [],[]
    for DATA in I.L.LOG_DATA:
        L_ID.append(str(DATA[0]).lower())
        L_MAIL.append(DATA[2])
    U_ID = input("Enter the UserName :  ").lower()
    if U_ID in L_ID:
        if L_MAIL[L_ID.index(U_ID)] is None:
            print("No E-Mail Id Associated with the Given UserName \n"
                  "Contact the ADMIN, for Password Reset.")
        else:
            while True:
                MAIL = input("Enter E-Mail Associated with the UserName (Hit Enter to Exit):  ").lower()
                if MAIL == '':
                    break
                elif MAIL == L_MAIL[L_ID.index(U_ID)].lower():
                    with open('DB.dat','rb') as DB:
                        BIN_DATA = I.P.load(DB)['MAIL']
                    SRV = I.SMTP.SMTP('smtp.gmail.com',587)
                    SRV.starttls()
                    SRV.login(BIN_DATA[0].decode(), BIN_DATA[1].decode())
                    while True:
                        OTP = str(I.DT.datetime.now().strftime('%f'))[1::2]\
                            + str(I.DT.datetime.now().strftime('%M'))[-1::]\
                            + str(I.DT.datetime.now().strftime('%m'))[::]
                        SUB = "UPSC Database Password Reset"
                        BODY = "OPT for Password Reset is   ' %s '" %OTP
                        SRV.sendmail(BIN_DATA[0].decode(),MAIL,'Subject:{}\n\n{}'.format(SUB,BODY))
                        IP_OTP = input("Enter OTP {Check Spam Section if Needed} (Hit Enter to Exit):  ")
                        I.S(2)
                        if IP_OTP == '':
                            break
                        elif IP_OTP == OTP:
                            while True:
                                N_PASS = input("Enter New Password (min length = 6):  ")
                                if len(N_PASS) < 6:
                                    print("Minimum Password Length is 6 Characters !!!  Try Another Password ...")
                                else:
                                    RE_PASS = input("Re-Enter he Password :  ")
                                    if N_PASS.lower() != RE_PASS.lower():
                                        print("Passwords doesn't Match !!!  Try Again ...")
                                    else:
                                        break
                            I.SQL_C.CR.execute('update LOG_DETAILS set PW = \'%s\' where ID = \'%s\'' % (N_PASS, U_ID))
                            print("Details Updated Successfully")
                            break
                        else:
                            print("Incorrect OTP !!!  Try Again ...")
                    break
                else:
                    print("E-Mail Id Doesn't Match !!! Try Again ... \n"
                          "Else Contact the ADMIN, for Password Reset.")
    else:
        print("This UserName ('%s') doesn't Exist !  Try Again ..." %U_ID)

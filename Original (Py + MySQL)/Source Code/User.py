from Main_Project import *


# noinspection PyGlobalUndefined
def FETCH_REG_DATA():
    global L_ANO
    L_ANO = []
    I.SQL_C.CR.execute('select ADM_NO from REGISTRATION_DETAILS')
    RD_DATA = I.SQL_C.CR.fetchall()
    for DATA in RD_DATA:
        L_ANO.append(str(DATA[0]).lower())


# noinspection PyGlobalUndefined
def PRINT_ADM():
    global L_ANO
    print("List of Entries (Admission No) : \n  ",'\'',end='')
    for DATA in L_ANO:
        if L_ANO.index(DATA) != len(L_ANO)-1:
            print(DATA,',  ',end='')
        else:
            print(DATA +'\'')


# noinspection PyGlobalUndefined
def VIEW():
    global L_ANO
    SRH_D = input("Enter Adm No to View it's Details :  ").lower()
    if SRH_D in L_ANO:
        I.SQL_C.CR.execute('select * from REGISTRATION_DETAILS where ADM_NO = \'%s\'' % SRH_D)
        DETAIL = I.SQL_C.CR.fetchone()
        print(
            "\n Admission No :  %s" %DETAIL[0],
            "\n Name of Candidate :  %s" %DETAIL[1],
            "\n Gender :  %s" %DETAIL[2],
            "\n Name of Examination :  %s" %DETAIL[3],
            "\n Year of Examination :  %s" %DETAIL[4],
            "\n Date of Birth :  %s" %DETAIL[5],
            "\n Education Qualification :  %s" %DETAIL[6],
            "\n Father's Name :  %s" %DETAIL[7],
            "\n Mother's Name :  %s" %DETAIL[8],
            "\n Nationality :  %s" %DETAIL[9],
            "\n Phone NO. :  %s" %DETAIL[10],
            "\n Mobile No. :  %s" %DETAIL[11],
            "\n E-Mail ID :  %s" %DETAIL[12],
            "\n Aadhar No. :  %s" %DETAIL[13],
            "\n Marital Status :  %s" %DETAIL[14],
            "\n Community :  %s" %DETAIL[15],
            "\n Minority :  %s" %DETAIL[16],
            "\n Address : \n\t%s,\n\t%s,\n\t%s" %(DETAIL[17],DETAIL[18],DETAIL[19]),
            "\n District :  %s" %DETAIL[20],
            "\n State :  %s" %DETAIL[21],
            "\n Area Pin Code :  %s" %DETAIL[22],
            "\n Studying in Sainik \\ Military School :  %s" %DETAIL[23],
            "\n Son of Military Personal :  %s" %DETAIL[24],
            "\n Failed in CPSS/PABT :  %s" %DETAIL[25],
            "\n Preference :  %s" %DETAIL[26],
        )
    else:
        print("No Data Found for '%s'" %SRH_D)


# noinspection PyGlobalUndefined
def MODIFY():
    global L_ANO
    CH_D = input("Enter Adm No to Change it's Details :  ")
    if CH_D in L_ANO:
        print("\n Select the Operation :"
              "\n \t 1. Name of Candidate"
              "\n \t 2. Gender"
              "\n \t 3. Name of Examination"
              "\n \t 4. Year of Examination"
              "\n \t 5. Date of Birth"
              "\n \t 6. Education Qualification"
              "\n \t 7. Father's Name"
              "\n \t 8. Mother's Name"
              "\n \t 9. Nationality"
              "\n \t 10. Phone NO."
              "\n \t 11. Mobile No."
              "\n \t 12. E-Mail ID"
              "\n \t 13. Aadhar No."
              "\n \t 14. Marital Status"
              "\n \t 15. Community"
              "\n \t 16. Minority"
              "\n \t 17. Address(Line 1)"
              "\n \t 18. Address(Line 2)"
              "\n \t 19. Address(Line 3)"
              "\n \t 20. District"
              "\n \t 21. State"
              "\n \t 22. Area Pin Code"
              "\n \t 23. Studying in Sainik \\ Military School"
              "\n \t 24. Son of Military Personal"
              "\n \t 25. Failed in CPSS/PABT"
              "\n \t 26. Preference")
        CH = input("What do you Want to Change :  ")
        print()
        if CH == '1':
            NAME = input("Name of Candidate :  ").replace(' ','').lower()[:50]
            I.SQL_C.CR.execute('update REGISTRATION_DETAILS set NAME = \'%s\' where ADM_NO = \'%s\''
                               %(NAME,CH_D))
            I.L_C.MODIFY.append([CH_D,'NAME'])
            print("Details Updated Successfully")
        elif CH == '2':
            GENDER = input("Gender (M/F):  ").replace(' ','').lower()[:1]
            I.SQL_C.CR.execute('update REGISTRATION_DETAILS set GENDER = \'%s\' where ADM_NO = \'%s\''
                               %(GENDER,CH_D))
            I.L_C.MODIFY.append([CH_D,'GENDER'])
            print("Details Updated Successfully")
        elif CH == '3':
            EXAMINATION = input("Name of Examination :  ").replace(' ','').lower()[:50]
            I.SQL_C.CR.execute('update REGISTRATION_DETAILS set EXAMINATION = \'%s\' where ADM_NO = \'%s\''
                               %(EXAMINATION,CH_D))
            I.L_C.MODIFY.append([CH_D,'EXAMINATION'])
            print("Details Updated Successfully")
        elif CH == '4':
            YEAR = input("Year of Examination :  ").replace(' ','').lower()[:4]
            I.SQL_C.CR.execute('update REGISTRATION_DETAILS set YEAR = \'%s\' where ADM_NO = \'%s\''
                               %(YEAR,CH_D))
            I.L_C.MODIFY.append([CH_D,'YEAR'])
            print("Details Updated Successfully")
        elif CH == '5':
            DOB = input("Date of Birth (DD MMM YYYY):  ").replace(' ','').lower()[:11]
            I.SQL_C.CR.execute('update REGISTRATION_DETAILS set DOB = \'%s\' where ADM_NO = \'%s\''
                               %(DOB,CH_D))
            I.L_C.MODIFY.append([CH_D,'DOB'])
            print("Details Updated Successfully")
        elif CH == '6':
            EDU_QUALIFICATION = input("Education Qualification :  ").replace(' ','').lower()[:100]
            I.SQL_C.CR.execute('update REGISTRATION_DETAILS set EDU_QUALIFICATION = \'%s\' where ADM_NO = \'%s\''
                               %(EDU_QUALIFICATION,CH_D))
            I.L_C.MODIFY.append([CH_D,'EDU_QUALIFICATION'])
            print("Details Updated Successfully")
        elif CH == '7':
            FATHER_NAME = input("Father's Name :  ").replace(' ','').lower()[:50]
            I.SQL_C.CR.execute('update REGISTRATION_DETAILS set FATHER_NAME = \'%s\' where ADM_NO = \'%s\''
                               %(FATHER_NAME,CH_D))
            I.L_C.MODIFY.append([CH_D,'FATHER_NAME'])
            print("Details Updated Successfully")
        elif CH == '8':
            MOTHER_NAME = input("Mother's Name :  ").replace(' ','').lower()[:50]
            I.SQL_C.CR.execute('update REGISTRATION_DETAILS set MOTHER_NAME = \'%s\' where ADM_NO = \'%s\''
                               %(MOTHER_NAME,CH_D))
            I.L_C.MODIFY.append([CH_D,'MOTHER_NAME'])
            print("Details Updated Successfully")
        elif CH == '9':
            NATIONALITY = input("Nationality :  ").replace(' ','').lower()[:10]
            I.SQL_C.CR.execute('update REGISTRATION_DETAILS set NATIONALITY = \'%s\' where ADM_NO = \'%s\''
                               %(NATIONALITY,CH_D))
            I.L_C.MODIFY.append([CH_D,'NATIONALITY'])
            print("Details Updated Successfully")
        elif CH == '10':
            PHONE_NO = input("Phone NO. :  ").replace(' ','').lower()[:10]
            I.SQL_C.CR.execute('update REGISTRATION_DETAILS set PHONE_NO = \'%s\' where ADM_NO = \'%s\''
                               %(PHONE_NO,CH_D))
            I.L_C.MODIFY.append([CH_D,'PHONE_NO'])
            print("Details Updated Successfully")
        elif CH == '11':
            MOBILE_NO = input("Mobile No. :  ").replace(' ','').lower()[:10]
            I.SQL_C.CR.execute('update REGISTRATION_DETAILS set MOBILE_NO = \'%s\' where ADM_NO = \'%s\''
                               %(MOBILE_NO,CH_D))
            I.L_C.MODIFY.append([CH_D,'MOBILE_NO'])
            print("Details Updated Successfully")
        elif CH == '12':
            E_MAIL = input("E-Mail ID :  ").replace(' ','').lower()[:75]
            I.SQL_C.CR.execute('update REGISTRATION_DETAILS set E_MAIL = \'%s\' where ADM_NO = \'%s\''
                               %(E_MAIL,CH_D))
            I.L_C.MODIFY.append([CH_D,'E_MAIL'])
            print("Details Updated Successfully")
        elif CH == '13':
            AADHAR_NO = input("Aadhar No. :  ").replace(' ','').lower()[:12]
            I.SQL_C.CR.execute('update REGISTRATION_DETAILS set AADHAR_NO = \'%s\' where ADM_NO = \'%s\''
                               %(AADHAR_NO,CH_D))
            I.L_C.MODIFY.append([CH_D,'AADHAR_NO'])
            print("Details Updated Successfully")
        elif CH == '14':
            MARITAL_STATUS = input("Marital Status (M/U):  ").replace(' ','').lower()[:1]
            I.SQL_C.CR.execute('update REGISTRATION_DETAILS set MARITAL_STATUS = \'%s\' where ADM_NO = \'%s\''
                               %(MARITAL_STATUS,CH_D))
            I.L_C.MODIFY.append([CH_D,'MARITAL_STATUS'])
            print("Details Updated Successfully")
        elif CH == '15':
            COMMUNITY = input("Community (GEN/OBC/ST/SC):  ").replace(' ','').lower()[:3]
            I.SQL_C.CR.execute('update REGISTRATION_DETAILS set COMMUNITY = \'%s\' where ADM_NO = \'%s\''
                               %(COMMUNITY,CH_D))
            I.L_C.MODIFY.append([CH_D,'COMMUNITY'])
            print("Details Updated Successfully")
        elif CH == '16':
            MINORITY = input("Minority (Y/N):  ").replace(' ','').lower()[:1]
            I.SQL_C.CR.execute('update REGISTRATION_DETAILS set MINORITY = \'%s\' where ADM_NO = \'%s\''
                               %(MINORITY,CH_D))
            I.L_C.MODIFY.append([CH_D,'MINORITY'])
            print("Details Updated Successfully")
        elif CH == '17':
            ADDRESS_L1 = input("Address (Line 1): ").replace(' ','').lower()[:25]
            I.SQL_C.CR.execute('update REGISTRATION_DETAILS set ADDRESS_L1 = \'%s\' where ADM_NO = \'%s\''
                               %(ADDRESS_L1,CH_D))
            I.L_C.MODIFY.append([CH_D,'ADDRESS_L1'])
            print("Details Updated Successfully")
        elif CH == '18':
            ADDRESS_L2 = input("Address (Line 2): ").replace(' ','').lower()[:25]
            I.SQL_C.CR.execute('update REGISTRATION_DETAILS set ADDRESS_L2 = \'%s\' where ADM_NO = \'%s\''
                               %(ADDRESS_L2,CH_D))
            I.L_C.MODIFY.append([CH_D,'ADDRESS_L2'])
            print("Details Updated Successfully")
        elif CH == '19':
            ADDRESS_L3 = input("Address (Line 3): ").replace(' ','').lower()[:25]
            I.SQL_C.CR.execute('update REGISTRATION_DETAILS set ADDRESS_L3 = \'%s\' where ADM_NO = \'%s\''
                               %(ADDRESS_L3,CH_D))
            I.L_C.MODIFY.append([CH_D,'ADDRESS_L3'])
            print("Details Updated Successfully")
        elif CH == '20':
            DISTRICT = input("District :  ").replace(' ','').lower()[:25]
            I.SQL_C.CR.execute('update REGISTRATION_DETAILS set DISTRICT = \'%s\' where ADM_NO = \'%s\''
                               %(DISTRICT,CH_D))
            I.L_C.MODIFY.append([CH_D,'DISTRICT'])
            print("Details Updated Successfully")
        elif CH == '21':
            STATE = input("State :  ").replace(' ','').lower()[:25]
            I.SQL_C.CR.execute('update REGISTRATION_DETAILS set STATE = \'%s\' where ADM_NO = \'%s\''
                               %(STATE,CH_D))
            I.L_C.MODIFY.append([CH_D,'STATE'])
            print("Details Updated Successfully")
        elif CH == '22':
            PIN = input("Area Pin Code :  ").replace(' ','').lower()[:6]
            I.SQL_C.CR.execute('update REGISTRATION_DETAILS set PIN = \'%s\' where ADM_NO = \'%s\''
                               %(PIN,CH_D))
            I.L_C.MODIFY.append([CH_D,'PIN'])
            print("Details Updated Successfully")
        elif CH == '23':
            MIL_STUDENT = input("Studying in Sainik \\ Military School (Y/N):  ").replace(' ','').lower()[:1]
            I.SQL_C.CR.execute('update REGISTRATION_DETAILS set MIL_STUDENT = \'%s\' where ADM_NO = \'%s\''
                               %(MIL_STUDENT,CH_D))
            I.L_C.MODIFY.append([CH_D,'MIL_STUDENT'])
            print("Details Updated Successfully")
        elif CH == '24':
            MIL_SON = input("Son of Military Personal (Y/N):  ").replace(' ','').lower()[:1]
            I.SQL_C.CR.execute('update REGISTRATION_DETAILS set MIL_SON = \'%s\' where ADM_NO = \'%s\''
                               %(MIL_SON,CH_D))
            I.L_C.MODIFY.append([CH_D,'MIL_SON'])
            print("Details Updated Successfully")
        elif CH == '25':
            CPSS_PABT = input("Failed in CPSS/PABT (Y/N):  ").replace(' ','').lower()[:1]
            I.SQL_C.CR.execute('update REGISTRATION_DETAILS set CPSS_PABT = \'%s\' where ADM_NO = \'%s\''
                               %(CPSS_PABT,CH_D))
            I.L_C.MODIFY.append([CH_D,'CPSS_PABT'])
            print("Details Updated Successfully")
        elif CH == '26':
            PREFERENCE = input("Preference (CH1,CH2,CH3) \n {IA: Indian Army, IN: Indian Navy, IAF: Indian Air Force}: "
                               "\n\t ").replace(' ','').lower()[:25]
            I.SQL_C.CR.execute('update REGISTRATION_DETAILS set PREFERENCE = \'%s\' where ADM_NO = \'%s\''
                               %(PREFERENCE,CH_D))
            I.L_C.MODIFY.append([CH_D,'PREFERENCE'])
            print("Details Updated Successfully")
        else:
            print("Invalid Input !!! Try Again ...")
    else:
        print("No Data Found for '%s'" %CH_D)


# noinspection PyGlobalUndefined
def ADD():
    global L_ANO
    print("#######   UPSC REGISTRATION   #######")
    print()
    ADM_NO = input("Enter the 4-Digit Admission No of the Candidate :  ").replace(' ','').lower()[-4:]
    if ADM_NO not in L_ANO:
        print("Enter the Following Details :")
        NAME = input("Name of Candidate :  ").replace(' ','').lower()[:50]
        GENDER = input("Gender (M/F):  ").replace(' ','').lower()[:1]
        EXAMINATION = input("Name of Examination :  ").replace(' ','').lower()[:50]
        YEAR = input("Year of Examination :  ").replace(' ','').lower()[:4]
        DOB = input("Date of Birth (DD.MMM.YYYY):  ").replace(' ','').lower()[:11]
        EDU_QUALIFICATION = input("Education Qualification :  ").replace(' ','').lower()[:100]
        FATHER_NAME = input("Father's Name :  ").replace(' ','').lower()[:50]
        MOTHER_NAME = input("Mother's Name :  ").replace(' ','').lower()[:50]
        NATIONALITY = input("Nationality :  ").replace(' ','').lower()[:10]
        PHONE_NO = input("Phone NO. :  ").replace(' ','').lower()[:10]
        MOBILE_NO = input("Mobile No. :  ").replace(' ','').lower()[:10]
        E_MAIL = input("E-Mail ID :  ").replace(' ','').lower()[:75]
        AADHAR_NO = input("Aadhar No. :  ").replace(' ','').lower()[:12]
        MARITAL_STATUS = input("Marital Status (M/U):  ").replace(' ','').lower()[:1]
        COMMUNITY = input("Community (GEN/OBC/ST/SC):  ").replace(' ','').lower()[:3]
        MINORITY = input("Minority (Y/N):  ").replace(' ','').lower()[:1]
        ADDRESS_L1 = input("Address (Line 1): ").replace(' ','').lower()[:25]
        ADDRESS_L2 = input("Address (Line 2): ").replace(' ','').lower()[:25]
        ADDRESS_L3 = input("Address (Line 3): ").replace(' ','').lower()[:25]
        DISTRICT = input("District :  ").replace(' ','').lower()[:25]
        STATE = input("State :  ").replace(' ','').lower()[:25]
        PIN = input("Area Pin Code :  ").replace(' ','').lower()[:6]
        MIL_STUDENT = input("Studying in Sainik \\ Military School (Y/N):  ").replace(' ','').lower()[:1]
        MIL_SON = input("Son of Military Personal (Y/N):  ").replace(' ','').lower()[:1]
        CPSS_PABT = input("Failed in CPSS/PABT (Y/N):  ").replace(' ','').lower()[:1]
        PREFERENCE = input("Preference (CH1,CH2,CH3) \n {IA: Indian Army, IN: Indian Navy, IAF: Indian Air Force}: "
                           "\n\t ").replace(' ','').lower()[:25]
        COM = '''insert into REGISTRATION_DETAILS VALUES(
        \'%s\',\'%s\',\'%s\',\'%s\',\'%s\',\'%s\',\'%s\',\'%s\',\'%s\',\'%s\',\'%s\',\'%s\',\'%s\',
        \'%s\',\'%s\',\'%s\',\'%s\',\'%s\',\'%s\',\'%s\',\'%s\',\'%s\',\'%s\',\'%s\',\'%s\',\'%s\',\'%s\')
        ''' %(ADM_NO,NAME,GENDER,EXAMINATION,YEAR,DOB,EDU_QUALIFICATION,FATHER_NAME,MOTHER_NAME,
              NATIONALITY,PHONE_NO,MOBILE_NO,E_MAIL,AADHAR_NO,MARITAL_STATUS,COMMUNITY,MINORITY,
              ADDRESS_L1,ADDRESS_L2,ADDRESS_L3,DISTRICT,STATE,PIN,MIL_STUDENT,MIL_SON,CPSS_PABT,PREFERENCE)
        I.SQL_C.CR.execute(COM)
        I.L_C.ADD.append(ADM_NO)
        print("All Details Added Successfully")
    else:
        print("Details for '%s' are Already Entered !!!" %ADM_NO)


# noinspection PyGlobalUndefined
def REMOVE():
    global L_ANO
    SRH_ID = input("Enter Admission No. to Remove :  ").lower()
    if SRH_ID in L_ANO:
        CONFIRM = input("DDo you Want to Remove '%s' (Y/N):  " % SRH_ID)
        if CONFIRM[0].upper() == 'Y':
            I.SQL_C.CR.execute('delete from REGISTRATION_DETAILS where ADM_NO = \'%s\'' % SRH_ID)
            I.L_C.REMOVE.append(SRH_ID)
            print("Data Removed Successfully")
        else:
            print("No Data Removed")
    else:
        print("No Data Found for '%s'" % SRH_ID)

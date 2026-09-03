from Main_Project import *


# noinspection PyGlobalUndefined
def CREATE_DB():
    I.SQL_C.CR.execute('create database UPSC')
    I.SQL_C.CR.execute('use UPSC')
    print('UPSC Database Created & Selected')
    I.S(3)

    I.SQL_C.CR.execute('create table LOG_DETAILS ('
                       'ID varchar(25) not null, PW varchar(25) not null, MAIL varchar(50) null,'
                       'primary key(ID))')
    I.SQL_C.CR.execute('insert into LOG_DETAILS (ID,PW) values ("ADMIN","ADMIN")')
    print('LOG_DETAILS Table Created')
    I.S(2)

    I.SQL_C.CR.execute('create table LOG ('
                       'S_NO smallint(4) zerofill not null auto_increment primary key,'
                       'DATE_TIME varchar(25), USER varchar(25),'
                       'ADDED varchar(100), REMOVED varchar(100), MODIFIED varchar(100))')
    print('LOG Table Created')
    I.S(2)

    COM = """create table REGISTRATION_DETAILS(
    ADM_NO varchar(4) primary key,
    NAME varchar(50),
    GENDER varchar(1),
    EXAMINATION varchar(50),
    YEAR varchar(4),
    DOB varchar(11),
    EDU_QUALIFICATION varchar(100),
    FATHER_NAME varchar(50),
    MOTHER_NAME varchar(50),
    NATIONALITY varchar(10),
    PHONE_NO varchar(10),
    MOBILE_NO varchar(10),
    E_MAIL varchar(75),
    AADHAR_NO varchar(12),
    MARITAL_STATUS varchar(1),
    COMMUNITY varchar(3),
    MINORITY varchar(1),
    ADDRESS_L1 varchar(25),
    ADDRESS_L2 varchar(25),
    ADDRESS_L3 varchar(25),
    DISTRICT varchar(25),
    STATE varchar(25),
    PIN varchar(6),
    MIL_STUDENT varchar(1),
    MIL_SON varchar(1),
    CPSS_PABT varchar(1),
    PREFERENCE varchar(25)
    )"""
    I.SQL_C.CR.execute(COM)
    print('REGISTRATION_DETAILS Table Created')
    I.S(2)


# noinspection PyGlobalUndefined
def SELECT_DB():
    I.SQL_C.CR.execute('use UPSC')
    print('UPSC Database Selected')
    I.S(3)

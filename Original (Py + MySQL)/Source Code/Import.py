import os as OS
import pickle as P
import datetime as DT
import smtplib as SMTP
from time import sleep as S
import mysql.connector as SQL


if not __name__ == 'First_Operation':
    import First_Operation as F_OP
if not __name__ == 'SQL_Connection':
    import SQL_Connection as SQL_C
if not __name__ == 'Recovery_Mail':
    import Recovery_Mail as R_M
if not __name__ == 'Log_Creator':
    import Log_Creator as L_C
if not __name__ == 'Login':
    import Login as L
if not __name__ == 'Admin':
    import Admin as A
if not __name__ == 'User':
    import User as U

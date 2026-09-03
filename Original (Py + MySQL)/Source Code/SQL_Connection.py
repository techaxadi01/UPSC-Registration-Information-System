from Main_Project import *


# noinspection PyGlobalUndefined
def CONNECT():
    global CON,CR
    with open('DB.dat','rb') as DB:
        BIN_DATA = I.P.load(DB)['DB']
    print("Connecting to Server ...")
    CON = I.SQL.connect(host=BIN_DATA[0].decode(), user=BIN_DATA[1].decode(), passwd=BIN_DATA[2].decode())
    CR = CON.cursor()
    if CON.is_connected():
        I.S(1)
        print("Connected to Server")
        I.S(1)


# noinspection PyGlobalUndefined
def DISCONNECT():
    global CON,CR
    print("Disconnecting ...")
    CON.commit()
    I.S(2)
    I.OS.system('cls')
    input("\n Press Enter to Continue")
    I.OS.system('cls')

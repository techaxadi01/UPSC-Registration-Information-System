from Main_Project import *


# noinspection PyGlobalUndefined
def START_FETCH():
    global D_T,USER,ADD,REMOVE,MODIFY
    USER = ''
    ADD = []
    REMOVE = []
    MODIFY = []
    D_T = I.DT.datetime.now().strftime('%c')


# noinspection PyGlobalUndefined
def INSERT_LOG():
    global D_T,USER,ADD,REMOVE,MODIFY
    I.SQL_C.CR.execute('insert into LOG (DATE_TIME,USER,ADDED,REMOVED,MODIFIED) values ('
                       '\'%s\',\'%s\',\'%s\',\'%s\',\'%s\')'
                       %(str(D_T).lower(),str(USER).lower(),
                         str(ADD).lower().replace('\'',''),
                         str(REMOVE).lower().replace('\'',''),
                         str(MODIFY).lower().replace('\'','')))

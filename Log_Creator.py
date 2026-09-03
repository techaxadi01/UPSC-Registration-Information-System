import datetime as DT
import db_connection as DB_C

USER = ""
ADD = []
REMOVE = []
MODIFY = []
D_T = ""

def START_FETCH():
    global D_T, USER, ADD, REMOVE, MODIFY
    USER = ""
    ADD = []
    REMOVE = []
    MODIFY = []
    D_T = DT.datetime.now().strftime('%c')

def INSERT_LOG():
    global D_T, USER, ADD, REMOVE, MODIFY
    log_count = DB_C.log_col.count_documents({}) + 1
    doc = {
        "s_no": str(log_count),
        "date_time": str(D_T).lower(),
        "user": str(USER).lower(),
        "added": str(ADD).lower().replace("'", ""),
        "removed": str(REMOVE).lower().replace("'", ""),
        "modified": str(MODIFY).lower().replace("'", "")
    }
    DB_C.log_col.insert_one(doc)

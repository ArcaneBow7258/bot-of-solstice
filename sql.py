from datetime import datetime
import sqlite3
con = None
def setup_db(clear = True):
    global con
    con = sqlite3.connect('game.db')
    with con:
        csr = con.cursor()
        if clear:
            csr.execute("DROP TABLE IF EXISTS users")
            #csr.execute("DELETE TABLE users")
            #csr.execute("DELETE TABLE users")
            #csr.execute("DELETE TABLE users")
            csr.execute("CREATE TABLE users(uid, create_date)")
def register_player(uid: int):
    with con:
        csr = con.cursor()
        csr.execute("INSERT INTO users VALUES(?, ?)", (uid, datetime.now().date()))
def check_registered(uid: int):
    with con:
        csr = con.cursor()
        res = csr.execute("SELECT uid FROM users where uid = ?", [uid])
        return res.fetchone() is not None
        
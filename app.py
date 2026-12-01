import sqlite3

def login(usuario, senha):
    conn = sqlite3.connect("lab.db")
    cur = conn.cursor()
    query = "SELECT * FROM users WHERE name = '" + usuario + "' AND password = '" + senha + "'"
    cur.execute(query)
    return cur.fetchone()

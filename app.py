import sqlite3
from contextlib import closing


def login(usuario, senha):
    with closing(sqlite3.connect("lab.db")) as conn:
        return conn.execute(
            "SELECT * FROM users WHERE name = ? AND password = ?",
            (usuario, senha),
        ).fetchone()

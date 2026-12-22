from db_con import get_connection
from sqlite3 import *


def users():
    con = get_connection()
    with con:
        c = con.cursor()
    c.execute("""
    CREATE TABLE IF NOT EXISTS users(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER NOT NULL,
    height INTEGER NOT NULL,
    phone TEXT NOT NULL)
    """)
    con.commit()


def predmet():
    con = get_connection()
    with con:
        c = con.cursor()
    c.execute("""
    CREATE TABLE IF NOT EXISTS predmet(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL)""")
    con.commit()


def grades():
    con = get_connection()
    with con:
        c = con.cursor()
    c.execute("""
    CREATE TABLE IF NOT EXISTS grades(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    resoult INTEGER NOT NULL,
    id_predmet INTEGER NOT NULL,
    id_user INTEGER NOT NULL,
    FOREIGN KEY (id_predmet) REFERENCES predmet (id),
    FOREIGN KEY (id_user) REFERENCES users (id)
    )""")
    con.commit()


def login_psw():
    con = get_connection()
    with con:
        c = con.cursor()
    c.execute("""
    CREATE TABLE IF NOT EXISTS login_psw_role(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    login TEXT NOT NULL,
    psw TEXT NOT NULL,
    user_role TEXT NOT NULL,
    id_user INTEGER NOT NULL,
    FOREIGN KEY (id_user) REFERENCES users (id))""")
    con.commit()


def types():
    con = get_connection()
    with con:
        c = con.cursor()
    c.execute("""
    CREATE TABLE IF NOT EXISTS types_(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL UNIQUE)""")
    con.commit()


def types_description():
    con = get_connection()
    with con:
        c = con.cursor()
    c.execute("""
    CREATE TABLE IF NOT EXISTS types_description(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    description TEXT NOT NULL,
    id_type INTEGER NOT NULL,
    FOREIGN KEY (id_type) REFERENCES types_ (id)
    )""")
    con.commit()


if __name__ == "__main__":
    # users()
    predmet()
    # grades()
    # login_psw()
    # types()
    # types_description()

import sqlite3

from src.db.db_con import get_connection
from src.evaluations import dict_group
from src.method_type import data_types


def user_insert(name, age, height, phone):
    try:
        con = get_connection()
        with con:
            c = con.cursor()
        c.execute(
            """INSERT INTO users (name, age, height, phone) VALUES (?, ?, ?, ?)""",
            (name, age, height, phone),
        )
        con.commit()
    except sqlite3.Error as error:
        print("ошибка")


def login_insert(login, psw, user_role, name):
    try:
        con = get_connection()
        with con:
            c = con.cursor()
        c.execute(
            """INSERT INTO login_psw_role (login, psw, user_role, id_user) VALUES (?,?,?, (select id from users where name = ?)) """,
            (login, psw, user_role, name),
        )
        con.commit()
    except sqlite3.Error as error:
        print("ошибка")


def predmet_insert(name):
    try:
        con = get_connection()
        with con:
            c = con.cursor()
        c.execute("""INSERT INTO predmet (name) VALUES (?) """, (name,))
        con.commit()
    except sqlite3.Error as error:
        print("ошибка")


def grades_insert(resoult, name_predmet, name_user):
    try:
        con = get_connection()
        with con:
            c = con.cursor()
        c.execute(
            """INSERT INTO grades (resoult, id_predmet, id_user) VALUES (?,
        (select id from predmet where name = ?),
        (select id from users where name = ?))
        
        """,
            (resoult, name_predmet, name_user),
        )
        con.commit()
    except sqlite3.Error as error:
        print("ошибка")


def types_insert(name):
    try:
        con = get_connection()
        with con:
            c = con.cursor()
        c.execute("""INSERT INTO types_ (name) VALUES (?) """, (name,))
        con.commit()
    except sqlite3.Error as error:
        print("ошибка")


def types_description_insert(name, description, id_type):
    try:
        con = get_connection()
        with con:
            c = con.cursor()
        c.execute(
            """INSERT INTO types_description (name, description, id_type) VALUES (?, ?, (select id from types_ where name = ?)) """,
            (name, description, id_type),
        )
        con.commit()
    except sqlite3.Error as error:
        print("ошибка")


if __name__ == "__main__":
    pass

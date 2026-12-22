import sqlite3

from src.db.db_con import get_connection


def update_method(description, name):
    try:
        con = get_connection()
        with con:
            c = con.cursor()
        c.execute(
            """
        UPDATE types_description SET description = ?
        WHERE name = ?
        """,
            (description, name),
        )
        con.commit()
    except sqlite3.Error as error:
        print("ошибка")

def update_user_info(column, info, name):
    try:
        con = get_connection()
        with con:
            c = con.cursor()
        c.execute(
            f"""
        UPDATE users SET {column} = ?
        WHERE name = ?
        """,
            (info, name),
        )
        con.commit()
    except sqlite3.Error as error:
        print("ошибка", error)
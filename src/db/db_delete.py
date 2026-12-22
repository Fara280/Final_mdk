import sqlite3

from src.db.db_con import get_connection


def delete_grades(name):
    try:
        con = get_connection()
        with con:
            c = con.cursor()
        c.execute(
            """
        DELETE FROM grades
        WHERE id_user = (select id from users where name = ?)
        """,
            (name,),
        )
        con.commit()
    except sqlite3.Error as error:
        print("обшибка", error)
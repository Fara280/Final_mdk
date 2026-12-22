import sqlite3

from src.db.db_con import get_connection


def user_sel():
    try:
        con = get_connection()
        with con:
            c = con.cursor()
        res = c.execute("""
        SELECT * FROM users
        """)
        res = res.fetchall()
        if not res:
            print("No data")
            return False
        return res
    except sqlite3.Error as error:
        print("ошибка: ", error)


def login_sel(login):
    try:
        con = get_connection()
        with con:
            c = con.cursor()
        res = c.execute(
            """
        SELECT * FROM login_psw_role where login = ?
        """,
            (login,),
        )
        res = res.fetchall()
        if not res:
            print("No data")
            return False
        return res
    except sqlite3.Error as error:
        print("ошибка: ", error)


def types_sel():
    try:
        con = get_connection()
        with con:
            c = con.cursor()
        res = c.execute("""
        SELECT * FROM types_
        """)
        res = res.fetchall()
        if not res:
            print("No data")
            return False
        return res
    except sqlite3.Error as error:
        print("ошибка: ", error)


def types_desc_sel(name):
    try:
        con = get_connection()
        with con:
            c = con.cursor()
        res = c.execute(
            """
        SELECT * FROM types_description where id_type = (select id from types_ where name = ?)
        """,
            (name,),
        )
        res = res.fetchall()
        if not res:
            print("No data")
            return False
        return res
    except sqlite3.Error as error:
        print("ошибка: ", error)


def desc_sel(name):
    try:
        con = get_connection()
        with con:
            c = con.cursor()
        res = c.execute(
            """
        SELECT description FROM types_description where name = ?
        """,
            (name,),
        )
        res = res.fetchall()
        if not res:
            print("No data")
            return False
        return res
    except sqlite3.Error as error:
        print("ошибка: ", error)

def predmet_sel():
    try:
        con = get_connection()
        with con:
            c = con.cursor()
        res = c.execute("""
        SELECT * FROM predmet
        """)
        res = res.fetchall()
        if not res:
            print("No data")
            return False
        return res
    except sqlite3.Error as error:
        print("обшибка: ", error)


def user_info_sel(name):
    try:
        con = get_connection()
        with con:
            c = con.cursor()
        res = c.execute(
            """
        SELECT * FROM users where name = ?
        """,
            (name,),
        )
        res = res.fetchall()
        if not res:
            print("No data")
            return False
        return res
    except sqlite3.Error as error:
        print("обшибка: ", error)


def grades_user_sel(name):
    try:
        con = get_connection()
        with con:
            c = con.cursor()
        res = c.execute(
            """
        SELECT predmet.name AS predmet, grades.resoult AS resoult FROM grades
        JOIN predmet ON grades.id_predmet = predmet.id
        WHERE grades.id_user = (select id from users where name = ?)
        ORDER BY grades.id
        """,
            (name,),
        )
        res = res.fetchall()
        if not res:
            print("No data")
            return False
        return res
    except sqlite3.Error as error:
        print("обшибка: ", error)



if __name__ == "__main__":
    print([{i["name"]: [i["phone"], i["age"]]} for i in user_sel()])
    # print([i["description"] for i in desc_sel("append()")][0])
    # print([i["description"] for i in types_desc_sel()])
    pass

from tkinter import *
from tkinter import messagebox
from tkinter.messagebox import askretrycancel

from Pr10 import work
from src.db.db_select import user_sel, login_sel


def close_window():
    login_win.destroy()


def log_in():
    try:
        username = entry_login.get()
        passwrd = entry_pass.get()
        users = [i["name"] for i in user_sel()]
        if username in users:
            login = [i["psw"] for i in login_sel(username)][0]
            role = [i["user_role"] for i in login_sel(username)][0]
            if passwrd != login:
                messagebox.askretrycancel(
                    title="Неверный пароль", message="Вы ввели неверный пароль"
                )
            else:
                if role == "admin":
                    messagebox.showinfo(
                        title="Вход выполнен", message="Добро пожаловать, админ"
                    )
                elif role == "user":
                    work()
                    print("Пользователь", username, "вошёл")

            pass
        else:
            askretrycancel(message="Неверный логин или пароль")
            entry_pass.delete(0, END)
            entry_login.delete(0, END)

    except:
        return


login_win = Tk()
login_win.geometry("400x250")
login_win.title("Вход в систему")
login_win.config(bg="#2D3E50")


lock = chr(128272)

auth_label = Label(
    text=f"{lock}Авторизация", font=("Arial", 16, "bold"), bg="#2D3E50", fg="white"
)
auth_label.pack(pady=10)

frame_main = Frame(login_win, bg="#2D3E50")
frame_main.pack()

login_icon = PhotoImage(file="login.png")
icon_label1 = Label(frame_main, image=login_icon, bg="#2D3E50")
icon_label1.grid(column=0, row=0, pady=10)

entry_login = Entry(
    frame_main,
)
entry_login.grid(column=1, row=0, pady=10)

pass_icon = PhotoImage(file="psw.png")
icon_label2 = Label(frame_main, image=pass_icon, bg="#2D3E50")
icon_label2.grid(column=0, row=1, padx=20)

entry_pass = Entry(
    frame_main,
)
entry_pass.grid(column=1, row=1, pady=20)

frame_ = Frame(login_win, bg="#2D3E50")
frame_.pack()

button_cancel = Button(frame_, text="Отмена", command=close_window, bg="gray")
button_cancel.grid(
    column=0,
    row=0,
    padx=35,
    pady=10,
)

button_login = Button(frame_, text="Войти", command=log_in, bg="red")
button_login.grid(
    column=1,
    row=0,
    padx=10,
    pady=10,
)
login_win.mainloop()

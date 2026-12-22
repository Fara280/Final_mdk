from tkinter import filedialog, messagebox
from tkinter.ttk import *

from evaluations import dict_group
from tkinter import *

from src.db.db_delete import delete_grades
from src.db.db_insert import grades_insert, predmet_insert
from src.db.db_select import types_sel, types_desc_sel, desc_sel, user_sel, predmet_sel, login_sel, grades_user_sel, \
    user_info_sel
from src.db.db_update import update_method, update_user_info


def work(login='admin'):
    role = [i["user_role"] for i in login_sel(login)][0]
    def save():
        try:
            focus = str(win.focus_get())
            if ".!notebook.!frame" in focus:
                text_frame = text1
            elif ".!notebook.!frame2" in focus:
                text_frame = text2
            path = filedialog.asksaveasfilename()
            if path != "":
                with open(path, "w") as file:
                    file.write(text_frame.get(0.0, END))
        except:
            return

    def open_file():
        try:
            focus = str(win.focus_get())
            if ".!notebook.!frame" in focus:
                text_frame = text1
            elif ".!notebook.!frame2" in focus:
                text_frame = text2
            path = filedialog.askopenfilename()
            if path != ():
                with open(path, "r") as file:
                    text = file.read()
            text_frame.delete("1.0", END)
            text_frame.insert("1.0", text)
        except:
            return
    columns = {"возраст": "age", "телефон": "phone", "рост": "height"}
    def upd_std():
        if role != "admin":
            messagebox.showwarning("Нет прав")
            return
        name = names_group.get()
        info = information.get()
        text = text1.get("1.0", END).strip()
        if text == "":
            return
        if info == "оценки":
            d = {}
            for i in text.split("\n"):
                k, v = i.split(":", 1)
                ball = []
                for j in v:
                    if j.isdigit():
                        ball.append(j)
                d[k.strip()] = ball
            name_predmet = []
            for i in predmet_sel():
                name_predmet.append(i["name"])
            delete_grades(name)
            for k in d:
                if k not in name_predmet:
                    predmet_insert(k)
                for b in d[k]:
                    grades_insert(b, k, name)
        else:
            update_user_info(columns[info], text, name)

    def upd_method():
        description = text2.get(0.0, END)
        name = method.get()
        update_method(description, name)

    def selected_method(event):
        text2.replace(0.0, END, [i["description"] for i in desc_sel(method.get())][0])

    def selected_type(event):
        method.config(values=[i["name"] for i in types_desc_sel(type.get())])

    def selected(event):
        fio = names_group.get()
        date = dict_group[fio]
        information.config(values=[i for i in date])

    def view_info(event):
        name = names_group.get()
        info = information.get()
        text = ""
        if info == "оценки":
            res = grades_user_sel(name)
            if not res:
                res = []
            d = {}
            for i in res:
                k = i["predmet"]
                if k not in d:
                    d[k] = []
                d[k].append(i["resoult"])
            for k in d:
                text = text + k + ": "
                for b in d[k]:
                    text = text + str(b) + " "
                text = text + "\n"
        else:
            column = columns[info]
            user = user_info_sel(name)[0]
            text = str(user[column])
        text1.replace("1.0", END, text)

    def about_programm():
        print("О программе: программа для работы  методами и с данными студентов ИСиП")

    def user_guide():
        print(
            "Руководство пользоввателя: Выберите студента и его параметр для просмотра и редактирования "
        )

    win = Tk()
    win.geometry("500x300")

    notebook = Notebook(win)
    notebook.pack(expand=True, fill=BOTH)

    frame_ocenki = Frame(notebook)
    frame_ocenki.pack()

    frame_methods = Frame(notebook)
    frame_methods.pack()

    notebook.add(frame_ocenki, text="Оценки")
    notebook.add(frame_methods, text="Методы")

    students = [i["name"] for i in user_sel()]

    names_group = Combobox(frame_ocenki, values=students)
    names_group.pack()
    names_group.bind("<<ComboboxSelected>>", selected)

    information = Combobox(frame_ocenki)
    information.pack()
    information.bind("<<ComboboxSelected>>", view_info)

    text1 = Text(frame_ocenki, height=10)
    text1.pack()

    types = [i["name"] for i in types_sel()]
    type = Combobox(frame_methods, values=types)
    type.pack()
    type.bind("<<ComboboxSelected>>", selected_type)

    method = Combobox(frame_methods)
    method.pack()
    method.bind("<<ComboboxSelected>>", selected_method)

    text2 = Text(frame_methods, height=10)
    text2.pack()

    btn_upd_std = Button(frame_ocenki, text="Обновить", command=upd_std)
    btn_upd_std.pack()

    btn_method = Button(frame_methods, text="Обновить", command=upd_method)
    btn_method.pack()

    win.option_add("*tearOff", False)
    main_menu = Menu(win)
    file_menu = Menu(win)
    file_menu.add_command(label="Выход", command=win.destroy)
    file_menu.add_command(label="Сохранить", command=save)
    file_menu.add_command(label="Открыть", command=open_file)

    help_menu = Menu(win)
    help_menu.add_command(label=" о программе", command=about_programm)
    help_menu.add_command(label="Руководство пользователя", command=user_guide)

    main_menu.add_cascade(label="Файл", menu=file_menu)
    main_menu.add_cascade(label="Справка", menu=help_menu)
    win.config(menu=main_menu)

    return win


if __name__ == "__main__":
    work().mainloop()

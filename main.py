import os
import shutil
from customtkinter import *

app = CTk()
app.geometry("600x400")
app.title("File Organizer")

path_entry = CTkEntry(app, width=300)
path_entry.place(relx=0.5, rely=0.47, anchor="center")

def organize():
    path = path_entry.get()
    files = os.listdir(path)

    for file in files:
        name, extension = os.path.splitext(file)
        extension = extension[1:]

        if extension == "":
            continue

        folder = path + "/" + extension

        if not os.path.exists(folder):
            os.makedirs(folder)

        shutil.move(path + "/" + file, folder + "/" + file)

CTkLabel(app, text="File Organizer").place(relx=0.5, rely=0.3, anchor="center")

CTkButton(app, text="Organize", command=organize).place(relx=0.5, rely=0.7, anchor="center")

app.mainloop()
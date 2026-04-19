import tkinter as tk
from tkinter import messagebox
from datetime import datetime

root = tk.Tk()
root.title("To-Do")

def add():
    t = entry.get().strip()
    d = date_entry.get().strip()
    tm = time_entry.get().strip()
    try:
        datetime.strptime(d+" "+tm, "%d-%m-%Y %H:%M")
        if t:
            listbox.insert(tk.END, f"{t} | {d} {tm}")
            entry.delete(0, tk.END)
            date_entry.delete(0, tk.END)
            time_entry.delete(0, tk.END)
        else:
            messagebox.showwarning("Warning", "Enter task")
    except:
        messagebox.showwarning("Warning", "Format: DD-MM-YYYY HH:MM")

def delete():
    if listbox.curselection():
        listbox.delete(listbox.curselection()[0])

def complete():
    if listbox.curselection():
        i = listbox.curselection()[0]
        task = listbox.get(i)
        if not task.startswith("✔ "):
            listbox.delete(i)
            listbox.insert(i, "✔ " + task)

def show_active():
    now = datetime.now()
    active.delete(0, tk.END)
    for item in listbox.get(0, tk.END):
        if not item.startswith("✔"):
            dt = item.split("|")[1].strip()
            if datetime.strptime(dt, "%d-%m-%Y %H:%M") >= now:
                active.insert(tk.END, item)

entry = tk.Entry(root, width=25)
entry.pack(pady=3)

date_entry = tk.Entry(root, width=25)
date_entry.pack(pady=3)

time_entry = tk.Entry(root, width=25)
time_entry.pack(pady=3)

tk.Button(root, text="Add", command=add).pack(pady=2)
tk.Button(root, text="Delete", command=delete).pack(pady=2)
tk.Button(root, text="Mark Completed", command=complete).pack(pady=2)
tk.Button(root, text="Active Tasks", command=show_active).pack(pady=2)

listbox = tk.Listbox(root, width=40)
listbox.pack(pady=5)

active = tk.Listbox(root, width=40)
active.pack(pady=5)

root.mainloop()
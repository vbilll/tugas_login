import tkinter as tk
from tkinter import messagebox

master = tk.Tk()
master.title("Program login")

tk.Label(master, text="username").grid(row=0)
tk.Label(master, text="password").grid(row=1)

username = tk.Entry(master)
password = tk.Entry(master, show="*")

username.grid(row=0, column=1)
password.grid(row=1, column=1)

def login():
    user = username.get()
    pw = password.get()
    if user == "sabil" and pw == "12345":
        messagebox.showinfo("sukses", "Login berhasil")
    elif user.isdigit():
        messagebox.showerror("error", "Username harus berupa huruf")
    elif not pw.isdigit():
        messagebox.showerror("error", "Password harus berupa angka")
    else:
        messagebox.showerror("error", "Username atau password salah")

bt_show = tk.Button(master, text="Login", command=login)
bt_show.grid(row=3, column=0, sticky=tk.W, pady=4)
tk.mainloop()


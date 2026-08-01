import tkinter as tk
from tkinter import messagebox

from auth import register_user, login_user
from session import start_session, end_session, is_logged_in, get_current_user


# ---------- FUNCTIONS ----------

def update_buttons():
    state = "disabled" if is_logged_in() else "normal"
    register_btn.config(state=state)
    login_btn.config(state=state)
    logout_btn.config(state="normal" if is_logged_in() else "disabled")


def clear():
    username.delete(0, tk.END)
    email.delete(0, tk.END)
    password.delete(0, tk.END)


def register():
    if is_logged_in():
        messagebox.showwarning("Warning", "Logout first!")
        return

    u = username.get().strip()
    e = email.get().strip()
    p = password.get().strip()

    if not u or not e or not p:
        messagebox.showwarning("Warning", "Fill all fields.")
        return

    if register_user(u, e, p):
        messagebox.showinfo("Success", "Registration Successful!")
        clear()
    else:
        messagebox.showerror(
            "Error",
            "Username or Email already exists!"
        )


def login():

    if is_logged_in():
        messagebox.showinfo(
            "Session",
            f"{get_current_user()} already logged in"
        )
        return

    u = username.get().strip()
    p = password.get().strip()

    if not u or not p:
        messagebox.showwarning(
            "Warning",
            "Enter username and password"
        )
        return

    if login_user(u, p):

        start_session(u)
        update_buttons()
        welcome(u)

    else:
        messagebox.showerror(
            "Failed",
            "Invalid username or password"
        )


def welcome(user):

    win = tk.Toplevel(root)
    win.title("Login Successful")
    win.geometry("400x220")
    win.configure(bg="white")

    tk.Label(
        win,
        text="LOGIN SUCCESSFUL",
        font=("Arial",20,"bold"),
        fg="green",
        bg="white"
    ).pack(pady=25)

    tk.Label(
        win,
        text=f"Welcome {user}",
        font=("Arial",16),
        bg="white"
    ).pack()

    tk.Button(
        win,
        text="OK",
        width=12,
        command=win.destroy
    ).pack(pady=25)


def logout():

    if is_logged_in():

        user = get_current_user()

        end_session()
        clear()
        update_buttons()

        messagebox.showinfo(
            "Logout",
            f"{user} logged out"
        )

    else:
        messagebox.showwarning(
            "Logout",
            "No active session"
        )


# ---------- GUI ----------

root = tk.Tk()
root.title("Secure Login System")
root.geometry("600x450")
root.configure(bg="#EAF2F8")
root.resizable(False,False)


tk.Label(
    root,
    text="Secure Login System",
    font=("Arial",22,"bold"),
    bg="#EAF2F8",
    fg="#003366"
).pack(pady=20)


frame = tk.Frame(
    root,
    bg="white",
    padx=30,
    pady=30,
    bd=2,
    relief="ridge"
)

frame.pack()


def create_entry(text,row,show=None):

    tk.Label(
        frame,
        text=text,
        bg="white",
        font=("Arial",11)
    ).grid(
        row=row,
        column=0,
        pady=10
    )

    e = tk.Entry(
        frame,
        width=30,
        font=("Arial",11),
        show=show
    )

    e.grid(
        row=row,
        column=1,
        padx=10
    )

    return e


username = create_entry("Username",0)
email = create_entry("Email",1)
password = create_entry("Password",2,"*")


btn_frame = tk.Frame(
    root,
    bg="#EAF2F8"
)

btn_frame.pack(pady=25)


register_btn = tk.Button(
    btn_frame,
    text="Register",
    width=12,
    bg="green",
    fg="white",
    command=register
)

register_btn.grid(row=0,column=0,padx=5)


login_btn = tk.Button(
    btn_frame,
    text="Login",
    width=12,
    bg="blue",
    fg="white",
    command=login
)

login_btn.grid(row=0,column=1,padx=5)


clear_btn = tk.Button(
    btn_frame,
    text="Clear",
    width=12,
    bg="orange",
    command=clear
)

clear_btn.grid(row=0,column=2,padx=5)


logout_btn = tk.Button(
    btn_frame,
    text="Logout",
    width=12,
    bg="red",
    fg="white",
    command=logout
)

logout_btn.grid(row=0,column=3,padx=5)


logout_btn.config(state="disabled")

update_buttons()


tk.Label(
    root,
    text="Python | Tkinter | SQLite | bcrypt",
    bg="#EAF2F8",
    fg="gray"
).pack(side="bottom",pady=10)


root.mainloop()
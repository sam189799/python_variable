
from tkinter import *
from tkinter import messagebox

# Main Window
root = Tk()
root.title("Login System")
root.geometry("500x550")
root.configure(bg="#1e293b")
root.resizable(False, False)

# Functions
def login():
    username = username_entry.get()
    password = password_entry.get()

    if username == "" or password == "":
        messagebox.showwarning("Warning", "Please fill all fields")

    elif username == "admin" and password == "12345":
        messagebox.showinfo("Success", "Login Successful!")
        welcome = Toplevel(root)
        welcome.title("Dashboard")
        welcome.geometry("350x200")
        welcome.configure(bg="#1e293b")

        Label(
            welcome,
            text=f"Welcome {username}!",
            font=("Arial", 22, "bold"),
            fg="white",
            bg="#1e293b"
        ).pack(pady=50)

    else:
        messagebox.showerror("Error", "Invalid Username or Password")


def reset():
    username_entry.delete(0, END)
    password_entry.delete(0, END)


def show_password():
    if show_var.get():
        password_entry.config(show="")
    else:
        password_entry.config(show="*")


def register():
    messagebox.showinfo("Register", "Registration feature coming soon!")


# Heading
heading = Label(
    root,
    text="LOGIN PAGE",
    font=("Arial", 28, "bold"),
    fg="white",
    bg="#1e293b"
)
heading.pack(pady=30)

# Login Frame
frame = Frame(root, bg="#334155", padx=30, pady=30)
frame.pack(padx=40, pady=10, fill="both")

# Username
Label(
    frame,
    text="Username",
    font=("Arial", 13, "bold"),
    fg="white",
    bg="#334155"
).pack(anchor="w")

username_entry = Entry(
    frame,
    font=("Arial", 14),
    width=25,
    bd=0
)
username_entry.pack(pady=10, ipady=8)

# Password
Label(
    frame,
    text="Password",
    font=("Arial", 13, "bold"),
    fg="white",
    bg="#334155"
).pack(anchor="w")

password_entry = Entry(
    frame,
    font=("Arial", 14),
    width=25,
    bd=0,
    show="*"
)
password_entry.pack(pady=10, ipady=8)

# Show Password
show_var = BooleanVar()

Checkbutton(
    frame,
    text="Show Password",
    variable=show_var,
    command=show_password,
    bg="#334155",
    fg="white",
    selectcolor="#334155",
    activebackground="#334155",
    activeforeground="white"
).pack(anchor="w", pady=5)

# Login Button
Button(
    frame,
    text="LOGIN",
    font=("Arial", 13, "bold"),
    bg="#22c55e",
    fg="white",
    width=20,
    bd=0,
    cursor="hand2",
    command=login
).pack(pady=15, ipady=5)

# Reset Button
Button(
    frame,
    text="RESET",
    font=("Arial", 12, "bold"),
    bg="#ef4444",
    fg="white",
    width=20,
    bd=0,
    cursor="hand2",
    command=reset
).pack(pady=5, ipady=5)

# Register Button
Button(
    root,
    text="Create New Account / Register",
    font=("Arial", 11),
    bg="#1e293b",
    fg="#38bdf8",
    bd=0,
    cursor="hand2",
    command=register
).pack(pady=20)

# Footer
Label(
    root,
    text="Python Tkinter Login System",
    font=("Arial", 10),
    fg="white",
    bg="#1e293b"
).pack(side=BOTTOM, pady=10)

root.mainloop()

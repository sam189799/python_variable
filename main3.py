import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Student Registration Form")
root.geometry("450x550")
root.resizable(False, False)

# Heading
heading = tk.Label(
    root,
    text="Student Registration Form",
    font=("Arial", 18, "bold"),
    fg="blue"
)
heading.grid(row=0, column=0, columnspan=2, pady=20)

# Name
tk.Label(root, text="Full Name:", font=("Arial", 11)).grid(row=1, column=0, padx=15, pady=10, sticky="w")
name_entry = tk.Entry(root, width=30)
name_entry.grid(row=1, column=1, padx=10, pady=10)

# Email
tk.Label(root, text="Email:", font=("Arial", 11)).grid(row=2, column=0, padx=15, pady=10, sticky="w")
email_entry = tk.Entry(root, width=30)
email_entry.grid(row=2, column=1, padx=10, pady=10)

# Mobile
tk.Label(root, text="Mobile Number:", font=("Arial", 11)).grid(row=3, column=0, padx=15, pady=10, sticky="w")
mobile_entry = tk.Entry(root, width=30)
mobile_entry.grid(row=3, column=1, padx=10, pady=10)

# Gender
tk.Label(root, text="Gender:", font=("Arial", 11)).grid(row=4, column=0, padx=15, pady=10, sticky="w")

gender_var = tk.StringVar(value="Male")

tk.Radiobutton(root, text="Male", variable=gender_var, value="Male").grid(row=4, column=1, sticky="w")
tk.Radiobutton(root, text="Female", variable=gender_var, value="Female").grid(row=5, column=1, sticky="w")

# Course
tk.Label(root, text="Course:", font=("Arial", 11)).grid(row=6, column=0, padx=15, pady=10, sticky="w")

course_var = tk.StringVar(value="B.Tech")

course_menu = tk.OptionMenu(root, course_var, "B.Tech", "BCA", "MCA", "MBA", "BBA")
course_menu.config(width=24)
course_menu.grid(row=6, column=1, padx=10, pady=10)

# Address
tk.Label(root, text="Address:", font=("Arial", 11)).grid(row=7, column=0, padx=15, pady=10, sticky="w")

address_entry = tk.Text(root, width=23, height=4)
address_entry.grid(row=7, column=1, padx=10, pady=10)

# Submit Function
def submit():
    name = name_entry.get()
    email = email_entry.get()
    mobile = mobile_entry.get()
    gender = gender_var.get()
    course = course_var.get()
    address = address_entry.get("1.0", tk.END).strip()

    if not name or not email or not mobile or not address:
        messagebox.showwarning("Warning", "Please fill all fields!")
    else:
        messagebox.showinfo(
            "Registration Successful",
            f"Name: {name}\nEmail: {email}\nMobile: {mobile}\nGender: {gender}\nCourse: {course}\nAddress: {address}"
        )

# Reset Function
def reset():
    name_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)
    mobile_entry.delete(0, tk.END)
    address_entry.delete("1.0", tk.END)
    gender_var.set("Male")
    course_var.set("B.Tech")

# Buttons
tk.Button(root, text="Submit", bg="green", fg="white",
          width=12, command=submit).grid(row=8, column=0, pady=20)

tk.Button(root, text="Reset", bg="red", fg="white",
          width=12, command=reset).grid(row=8, column=1, pady=20)

root.mainloop()
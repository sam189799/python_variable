import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Temperature Converter")
root.geometry("400x350")
root.resizable(False, False)

# Heading
tk.Label(
    root,
    text="Temperature Converter",
    font=("Arial", 18, "bold"),
    fg="blue"
).grid(row=0, column=0, columnspan=2, pady=20)

# Temperature Input
tk.Label(root, text="Enter Temperature:").grid(
    row=1, column=0, padx=10, pady=10
)

temp_entry = tk.Entry(root)
temp_entry.grid(row=1, column=1, padx=10, pady=10)

# From Unit
tk.Label(root, text="From:").grid(row=2, column=0, pady=10)

from_unit = tk.StringVar(value="Celsius")

tk.OptionMenu(
    root, from_unit, "Celsius", "Fahrenheit", "Kelvin"
).grid(row=2, column=1)

# To Unit
tk.Label(root, text="To:").grid(row=3, column=0, pady=10)

to_unit = tk.StringVar(value="Fahrenheit")

tk.OptionMenu(
    root, to_unit, "Celsius", "Fahrenheit", "Kelvin"
).grid(row=3, column=1)

# Conversion Function
def convert():
    try:
        temp = float(temp_entry.get())

        # Convert input to Celsius
        if from_unit.get() == "Celsius":
            celsius = temp
        elif from_unit.get() == "Fahrenheit":
            celsius = (temp - 32) * 5 / 9
        else:
            celsius = temp - 273.15

        # Convert Celsius to target unit
        if to_unit.get() == "Celsius":
            result = celsius
        elif to_unit.get() == "Fahrenheit":
            result = (celsius * 9 / 5) + 32
        else:
            result = celsius + 273.15

        result_label.config(
            text=f"Result: {result:.2f} {to_unit.get()}"
        )

    except ValueError:
        messagebox.showerror("Error", "Please enter a valid temperature!")

# Convert Button
tk.Button(
    root,
    text="Convert",
    bg="green",
    fg="white",
    width=15,
    command=convert
).grid(row=4, column=0, columnspan=2, pady=20)

# Result
result_label = tk.Label(
    root,
    text="Result:",
    font=("Arial", 14, "bold"),
    fg="blue"
)
result_label.grid(row=5, column=0, columnspan=2, pady=10)

root.mainloop()
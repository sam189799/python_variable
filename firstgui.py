import tkinter as tk

root = tk.Tk()
root.title("My First GUI")
root.geometry("400x300")

label = tk.Label(root, text="Welcome to Python GUI") #label use for diplay text
label.pack()

button = tk.Button(root, text="Click Me")#button use for perform na action
button.pack()

root.mainloop()
import tkinter as tk
# menu is create menu
#canvas is draw and design graphics
root = tk.Tk()
root.title("My Application")
root.geometry("500x400")
frame = tk.Frame(root, bg="lightblue")
frame.pack()#frames is group of widgets
tk.Label(root, text="Enter Name").pack()#label is display text
tk.Entry(root).pack()#entry is single line input
tk.Button(root, text="Submit").pack()#button perform an action
      #layout manager
#pack() – Arranges widgets in blocks
#grid() – Arranges widgets in rows and columns
#place() – Positions widgets using specific coordinates
 #event handling
def show_message():
    print("Button Clicked!")

tk.Button(root, text="Click Me",
          command=show_message).pack()
root.mainloop()

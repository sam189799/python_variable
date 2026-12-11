
from tkinter import *
from PIL import Image, ImageTk

root = Tk()
root.title("My Application")
root.geometry("600x500")

# Load JPG image
img = Image.open(
    r"C:\Users\Bcc\Pictures\WhatsApp Image 2025-09-19 at 22.38.54_3ff97a1d.jpg"
)

# Resize image
img = img.resize((300, 300))

# Convert image
icon = ImageTk.PhotoImage(img)

# Set window icon
root.iconphoto(True, icon)

# Display image
label = Label(root, image=icon)
label.pack(pady=20)

# Add heading
heading = Label(root, text="Welcome", font=("Arial", 20))
heading.pack()

# Add button
button = Button(root, text="Click Me", command=lambda: print("Button Clicked"))
button.pack(pady=20)

root.mainloop()


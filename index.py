from tkinter import *
import random

# Create window
root = Tk()
root.title("🎨 Color magic!")
root.geometry("600x700")
colors = ["red", "green", "yellow", "orange", "black", "purple", "blue", "indigo"]
def change_color():
    root.config(bg=random.choice(colors))

    # Button
btn = Button(root, text="Change Color!", font=("Arial", 16),
                 command=change_color)
btn.pack(pady=60)
root.mainloop()
from tkinter import *

root = Tk()
root.title("Timer Event")
root.geometry("400x300")

def message():
    label.config(text="Time is over!")

label = Label(root, text="Timer started...")
label.pack()

root.after(3000, message)

root.mainloop()
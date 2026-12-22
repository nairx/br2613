from tkinter import *
from tkinter import ttk

root = Tk()
root.geometry("800x400")
root.option_add("*Font",("Arial",21))

courses = ["Java","Python","SQL"]

combo = ttk.Combobox(root,values=courses)
combo.pack()

def show():
    print(combo.get())

Button(root,text="Submit",command=show).pack()
root.mainloop()
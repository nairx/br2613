from tkinter import *
root = Tk()
root.geometry("800x400")
root.option_add("*Font",("Arial",21))
python = BooleanVar()
java = BooleanVar()
Checkbutton(root,text="Pyhon",variable=python).pack()
Checkbutton(root,text="Java",variable=java).pack()
def show():
    print("Python",python.get())
    print("Java",java.get())
Button(root,text="Submit",command=show).pack()
root.mainloop()
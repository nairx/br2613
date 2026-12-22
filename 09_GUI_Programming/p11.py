from tkinter import *
root = Tk()
root.geometry("800x400")
root.option_add("*Font",("Arial",21))

gender = StringVar(value=0)

Radiobutton(root,text="Male",variable=gender,value="Male").pack()
Radiobutton(root,text="Female",variable=gender,value="Female").pack()

def show():
    print(gender.get())

Button(root,text="Submit",command=show).pack()
root.mainloop()
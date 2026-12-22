from tkinter import *
root = Tk()
root.geometry("800x400")
root.option_add("*Font",("Arial",21))


text = Text(root,height=10,width=40)
text.pack()

def show():
    data = text.get("1.0",END)
    print(data)

Button(root,text="Submit",command=show).pack()
root.mainloop()
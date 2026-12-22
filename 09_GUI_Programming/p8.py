from tkinter import *
root = Tk()
root.geometry("800x400")
menu_bar = Menu(root)

label = Label(root,text="Broadridge",font=("Arial",21))
label.place(x=10,y=50)

label1 = Label(root,text="Wipro",font=("Arial",21))
label1.place(x=10,y=150)

root.mainloop()
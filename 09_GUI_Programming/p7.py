from tkinter import *
root = Tk()
root.geometry("800x400")
menu_bar = Menu(root)

label = Label(root,text="Broadridge",font=("Arial",21))
label.grid(row=0,column=0)

label1 = Label(root,text="Wipro",font=("Arial",21))
label1.grid(row=0,column=1)

root.mainloop()
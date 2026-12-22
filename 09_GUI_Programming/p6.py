from tkinter import *
root = Tk()
root.geometry("800x400")
menu_bar = Menu(root)

label = Label(root,text="Broadridge",font=("Arial",21))
label.pack(side="top",anchor="w",padx=10,pady=20)

root.mainloop()
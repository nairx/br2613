from tkinter import *
root = Tk()
root.geometry("800x400")
menu_bar = Menu(root)
file_menu = Menu(menu_bar,tearoff=0)
file_menu.add_command(label="New")
menu_bar.add_cascade(label="File",menu=file_menu)
root.config(menu=menu_bar)
root.mainloop()
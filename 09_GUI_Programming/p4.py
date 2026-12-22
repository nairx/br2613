from tkinter import *
root = Tk()
root.geometry("800x400")
menu_bar = Menu(root)
def file_new():
    print("File>New")
def file_open():
    print("File>Open")
def file_exit():
    root.destroy()

file_menu = Menu(menu_bar,tearoff=0)

file_menu.add_command(label="New",command=file_new)
file_menu.add_command(label="Open",command=file_open)
file_menu.add_separator()
file_menu.add_command(label="Exit",command=file_exit)

menu_bar.add_cascade(label="File",menu=file_menu)

edit_menu = Menu(menu_bar,tearoff=0)

edit_menu.add_command(label="Undo")
edit_menu.add_command(label="Cut")

menu_bar.add_cascade(label="Edit",menu=edit_menu)

root.config(menu=menu_bar)

root.mainloop()
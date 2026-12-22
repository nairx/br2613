from tkinter import *

root = Tk()

root.geometry("800x600")
root.title("My Application")

label = Label(root,text="Welcome to Broadridge",font=("Arial",20))
label.pack()

def greet():
    nameTxt = name.get()
    message.config(text="Hello "+nameTxt)
    # print("Hello World")


name = Entry(root,font=("Arial",24))
name.pack(pady=50)

button = Button(root,text="Submit",font=("Arial",14),command=greet)
button.pack()

message = Label(root,font=("Arial",24))
message.pack(pady=50)

root.mainloop()
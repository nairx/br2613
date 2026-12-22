from tkinter import *

root = Tk()

root.geometry("800x600")
root.title("My Application")

label = Label(root,text="Welcome to Broadridge",font=("Arial",20))
label.pack()

def greet():
    message.config(text="Hello World")
    # print("Hello World")

button = Button(root,text="Submit",font=("Arial",14),command=greet)
button.pack()

message = Label(root,font=("Arial",24))
message.pack()

root.mainloop()
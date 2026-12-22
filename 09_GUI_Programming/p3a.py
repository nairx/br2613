#Login Form

from tkinter import *

root = Tk()

root.geometry("800x600")
root.title("My Application")

email = Label(root, text="Email", font=("Arial", 14))
email.pack()
 
email_entry = Entry(root)
email_entry.pack()


password = Label(root, text="Password", font=("Arial", 14))
password.pack()
 
password_entry = Entry(root, show="*")
password_entry.pack()

def login():
    email = email_entry.get()
    password = password_entry.get()
    if email == "admin" and password == "admin":
        message.config(text="Login Successful")
    else:
        message.config(text="Access Denied")


button = Button(root,text="Submit",font=("Arial",14),command=login)
button.pack()
 
message = Label(root,font=("Arial",24))
message.pack()


root.mainloop()
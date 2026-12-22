from tkinter import messagebox
# messagebox.showinfo("Information","Record saved successfuully")
# messagebox.showerror("Error","Invalid Input")
# messagebox.showwarning("Warning","Please enter your name")
result = messagebox.askyesno("Confirm","Do you want to delete?")
if result:
    print("Deleted")
else:
    print("Cancelled")
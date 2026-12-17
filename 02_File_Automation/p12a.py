print("Student Management System")
print("Accept student information and save in text file")

while True:
    menu = """
    1. Add Student
    2. View Students
    3. Search Student
    4. Exit
    """
    print(menu)
    ch = input("Enter your choice: ")
    if ch == "1":
        while True:
            name = input("Name: ")
            age = input("Age: ")
            course = input("Course: ")
            phone = input("Phone: ")
            
            with open("students.txt", "a") as file:
                file.write(f"{name},{age},{course},{phone}\n")

            choice = input("Do you want to register more students?(y/n)")
            if choice != 'y':
                break
    elif ch == "2":
        with open("students.txt",'r') as file:
            data = file.read()
            print(data)
    elif ch == "3":
        name = input("Enter name: ")
        with open("students.txt", "r") as file:
            for line in file:
                if name in line:
                    print(line)
    else:
        break

print("Thank you!")
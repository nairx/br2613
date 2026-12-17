print("Student Management System")
print("Accept student information and save in text file")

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

print("Student information saved successfully!")
import sqlite3

from StudentManager import StudentManager
 
def menu(manager: StudentManager):
    while True:
        print("\n==========================================")
        print("         STUDENT MANAGEMENT SYSTEM")
        print("==========================================")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")
        print("==========================================")
        choice = input("Enter your choice: ").strip()
 
        try:
            if choice == "1":
                name = input("Enter name: ").strip()
                age = int(input("Enter age: ").strip())
                course = input("Enter course: ").strip()
                manager.add_student(name, age, course)
 
            elif choice == "2":
                manager.view_all_students()
 
            elif choice == "3":
                student_id = int(input("Enter student ID to search: ").strip())
                manager.search_student(student_id)
 
            elif choice == "4":
                student_id = int(input("Enter student ID to update: ").strip())
                name = input("Enter new name: ").strip()
                age = int(input("Enter new age: ").strip())
                course = input("Enter new course: ").strip()
                manager.update_student(student_id, name, age, course)
 
            elif choice == "5":
                student_id = int(input("Enter student ID to delete: ").strip())
                manager.delete_student(student_id)
 
            elif choice == "6":
                manager.close()
                break
 
            else:
                print("Invalid choice. Please enter 1-6.")
        except ValueError:
            print("Please enter a valid number for ID/age.")
        except sqlite3.Error as err:
            print(f"SQLite error: {err}")
 
 
if __name__ == "__main__":
    db_manager = StudentManager("school.db")
    menu(db_manager)
 
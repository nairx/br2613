import sqlite3
 
 
class StudentManager:
    def __init__(self, db_path="school.db"):
        self.db_path = db_path
        self.conn = sqlite3.connect(self.db_path)
        self.cursor = self.conn.cursor()
        self._init_table()
 
    def _init_table(self):
        self.cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS students (
                student_id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                age INTEGER NOT NULL,
                course TEXT NOT NULL
            )
            """
        )
        self.conn.commit()
 
    def add_student(self, name, age, course):
        query = "INSERT INTO students (name, age, course) VALUES (?, ?, ?)"
        self.cursor.execute(query, (name, age, course))
        self.conn.commit()
        print(f"Student added successfully (ID: {self.cursor.lastrowid}).")
 
    def view_all_students(self):
        self.cursor.execute("SELECT student_id, name, age, course FROM students ORDER BY student_id")
        rows = self.cursor.fetchall()
        if not rows:
            print("No students found.")
            return
        print("\nID  | Name                 | Age | Course")
        print("-" * 52)
        for student_id, name, age, course in rows:
            print(f"{student_id:<3} | {name:<20} | {age:<3} | {course}")
 
    def search_student(self, student_id):
        query = "SELECT student_id, name, age, course FROM students WHERE student_id = ?"
        self.cursor.execute(query, (student_id,))
        row = self.cursor.fetchone()
        if row:
            student_id, name, age, course = row
            print(f"Found -> ID: {student_id} | Name: {name} | Age: {age} | Course: {course}")
        else:
            print("Student not found.")
 
    def update_student(self, student_id, name, age, course):
        query = """
            UPDATE students
            SET name = ?, age = ?, course = ?
            WHERE student_id = ?
        """
        self.cursor.execute(query, (name, age, course, student_id))
        self.conn.commit()
        if self.cursor.rowcount > 0:
            print("Student updated successfully.")
        else:
            print("Student not found.")
 
    def delete_student(self, student_id):
        query = "DELETE FROM students WHERE student_id = ?"
        self.cursor.execute(query, (student_id,))
        self.conn.commit()
        if self.cursor.rowcount > 0:
            print("Student deleted successfully.")
        else:
            print("Student not found.")
 
    def close(self):
        if self.cursor:
            self.cursor.close()
        if self.conn:
            self.conn.close()
            print("Database connection closed.")
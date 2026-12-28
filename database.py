import sqlite3

def create_database():

    connection = sqlite3.connect("database/students.db")

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER,
            department TEXT,
            marks REAL
        )
    """)

    connection.commit()

    connection.close()

    print("Student database created successfully!")

def add_student(name, age, department, marks):

    connection = None

    try:
        connection = sqlite3.connect("database/students.db")
        cursor = connection.cursor()

        cursor.execute("""
            INSERT INTO students (name, age, department, marks)
            VALUES (?, ?, ?, ?)
        """, (name, age, department, marks))

        connection.commit()

        print("Student added successfully!")
        return True

    except sqlite3.Error as error:

        print("Database Error:", error)
        return False

    finally:

        if connection:
            connection.close()
            
def view_students():
    conn = sqlite3.connect("database/students.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")
    records = cursor.fetchall()

    conn.close()

    return records

#view_students()

def search_student(student_id):

    connection = sqlite3.connect("database/students.db")
    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM students WHERE id = ?",
        (student_id,)
    )

    student = cursor.fetchone()

    if student:
        print("\nStudent Found!")
        print("ID:", student[0])
        print("Name:", student[1])
        print("Age:", student[2])
        print("Department:", student[3])
        print("Marks:", student[4])

    else:
        print("Student not found!")

    connection.close()

#search_student(1)

def update_student(student_id, new_marks):

    connection = sqlite3.connect("database/students.db")
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE students
        SET marks = ?
        WHERE id = ?
    """, (new_marks, student_id))

    connection.commit()

    if cursor.rowcount > 0:
        print("Student marks updated successfully!")
    else:
        print("Student not found!")

    connection.close()

#update_student(1, 98)

def update_student_details(student_id, name, age, department, marks):

    conn = sqlite3.connect("database/students.db")
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE students
        SET name = ?, age = ?, department = ?, marks = ?
        WHERE id = ?
    """, (name, age, department, marks, student_id))

    conn.commit()
    conn.close()

    print("Student details updated successfully!")

def delete_student(student_id):

    connection = sqlite3.connect("database/students.db")
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM students WHERE id = ?",
        (student_id,)
    )

    connection.commit()

    if cursor.rowcount > 0:
        print("Student deleted successfully!")
    else:
        print("Student not found!")

    connection.close()

#delete_student(3)
#view_students()
def get_student_by_id(student_id):

    conn = sqlite3.connect("database/students.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM students WHERE id = ?",
        (student_id,)
    )

    student = cursor.fetchone()

    conn.close()

    return student

create_database()
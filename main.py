from database import get_connection


# CREATE TABLE
def create_table():
    conn = get_connection()
    cursor = conn.cursor()

    query = """
    CREATE TABLE IF NOT EXISTS students (
        id SERIAL PRIMARY KEY,
        name VARCHAR(100),
        age INT
    )
    """

    cursor.execute(query)
    conn.commit()

    print("Table created successfully!")

    cursor.close()
    conn.close()


# INSERT DATA
def insert_student(name, age):
    conn = get_connection()
    cursor = conn.cursor()

    query = """
    INSERT INTO students (name, age)
    VALUES (%s, %s)
    """

    cursor.execute(query, (name, age))
    conn.commit()

    print("Student inserted successfully!")

    cursor.close()
    conn.close()


# READ DATA
def get_students():
    conn = get_connection()
    cursor = conn.cursor()

    query = "SELECT * FROM students"

    cursor.execute(query)

    students = cursor.fetchall()

    print("\nStudent Records:\n")

    for student in students:
        print(student)

    cursor.close()
    conn.close()


# UPDATE DATA
def update_student(student_id, new_age):
    conn = get_connection()
    cursor = conn.cursor()

    query = """
    UPDATE students
    SET age = %s
    WHERE id = %s
    """

    cursor.execute(query, (new_age, student_id))
    conn.commit()

    print("Student updated successfully!")

    cursor.close()
    conn.close()


# DELETE DATA
def delete_student(student_id):
    conn = get_connection()
    cursor = conn.cursor()

    query = """
    DELETE FROM students
    WHERE id = %s
    """

    cursor.execute(query, (student_id,))
    conn.commit()

    print("Student deleted successfully!")

    cursor.close()
    conn.close()


# MENU
while True:
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Create Table")
    print("2. Insert Student")
    print("3. View Students")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        create_table()

    elif choice == "2":
        name = input("Enter student name: ")
        age = int(input("Enter student age: "))

        insert_student(name, age)

    elif choice == "3":
        get_students()

    elif choice == "4":
        student_id = int(input("Enter student ID: "))
        new_age = int(input("Enter new age: "))

        update_student(student_id, new_age)

    elif choice == "5":
        student_id = int(input("Enter student ID to delete: "))

        delete_student(student_id)

    elif choice == "6":
        print("Exiting program...")
        break

    else:
        print("Invalid choice!")
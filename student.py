import os
import sqlite3
import msvcrt
import sys

def initialize_database():
    conn = sqlite3.connect('students.db')
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS ADMIN(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            password TEXT NOT NULL
        )
    ''')

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Student(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id TEXT NOT NULL UNIQUE,
            name TEXT NOT NULL,
            age INTEGER NOT NULL,
            gender TEXT NOT NULL,
            dob TEXT NOT NULL,
            address TEXT NOT NULL,
            phone TEXT NOT NULL,
            email TEXT NOT NULL,
            course TEXT NOT NULL,
            year INTEGER NOT NULL,
            degree TEXT NOT NULL
        )
    ''')

    conn.commit()
    conn.close()

def input_password(prompt="Password: "):
    print(prompt, end="", flush=True)
    password = ""
    while True:
        char = msvcrt.getwch()
        if char in ['\r', '\n']:
            print()
            break
        elif char == '\b': 
            if password:
                sys.stdout.write('\b \b')
                sys.stdout.flush()
                password = password[:-1]
        else:
            sys.stdout.write("*")
            sys.stdout.flush()
            password += char
    return password

def create_admin_if_not_exists():
    conn = sqlite3.connect('students.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM ADMIN")
    existing_admin = cursor.fetchone()

    if not existing_admin:
        print("\n=== Admin Setup ===")
        username = input("Enter admin username: ")
        password = input_password("Enter admin password: ")
        cursor.execute("INSERT INTO ADMIN (username, password) VALUES (?, ?)", (username, password))
        conn.commit()
        print("Admin account created successfully!\n")
    conn.close()


def admin_login():
    conn = sqlite3.connect('students.db')
    cursor = conn.cursor()
    username = input("Enter username: ")
    password = input_password("Enter password: ")

    cursor.execute("SELECT * FROM ADMIN WHERE username = ? AND password = ?", (username, password))
    admin = cursor.fetchone()
    conn.close()

    if admin:
        print("Login Successful!\n")
        return True
    else:
        print("Invalid credentials! Try again.\n")
        return False

def add_student():
    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()

    print("\n==== Add New Student ====")
    student_id = input("Enter Student ID: ")
    name = input("Enter Name: ")
    age = int(input("Enter Age: "))
    gender = input("Enter Gender (M/F): ").strip().upper()
    while gender not in ['M', 'F']:
        print("Invalid input! Please enter 'M' or 'F'")
        gender = input("Enter Gender (M/F): ").strip().upper()

    dob = input("Enter Date of Birth (YYYY-MM-DD): ")
    address = input("Enter Address: ")
    phone = input("Enter Phone Number: ")
    email = input("Enter Email: ")
    course = input("Enter Course: ")
    year = int(input("Enter Year: "))
    degree = input("Enter Degree: ")

    try:
        cursor.execute('''
            INSERT INTO Student (student_id, name, age, gender, dob, address, phone, email, course, year, degree)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (student_id, name, age, gender, dob, address, phone, email, course, year, degree))

        conn.commit()
        print("Student added successfully!\n")
    except sqlite3.IntegrityError:
        print("\nError: Student ID already exists!")
    except Exception as e:
        print("\nSomething went wrong:", e)
    finally:
        conn.close()


def view_student():
    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Student")
    students = cursor.fetchall()
    conn.close()

    if not students:
        print("No student found.\n")
        return

    print("\n" + "=" * 120)
    print(f"{'ID':<5} {'Student Id':<15} {'Name':<20} {'Age':<5} {'Gender':<8} {'DOB':<12} {'Address':<20} {'Phone':<15} {'Email':<25} {'Course':<15} {'Year':<5} {'Degree':<10}")
    print("=" * 120)
    for s in students:
        print(f"{s[0]:<5} {s[1]:<15} {s[2]:<20} {s[3]:<5} {s[4]:<8} {s[5]:<12} {s[6]:<20} {s[7]:<15} {s[8]:<25} {s[9]:<15} {s[10]:<5} {s[11]:<10}")
    print("=" * 120 + "\n")


def update_student():
    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()
    student_id = input("Enter Student ID to update: ")
    cursor.execute("SELECT * FROM Student WHERE student_id = ?", (student_id,))
    student = cursor.fetchone()

    if not student:
        print("Student not found.\n")
        conn.close()
        return

    print("\n==== Update Student ====")
    name = input(f"Enter Name [{student[2]}]: ") or student[2]
    age = input(f"Enter Age [{student[3]}]: ") or student[3]
    gender = input(f"Enter Gender (M/F) [{student[4]}]: ") or student[4]
    dob = input(f"Enter Date of Birth [{student[5]}]: ") or student[5]
    address = input(f"Enter Address [{student[6]}]: ") or student[6]
    phone = input(f"Enter Phone [{student[7]}]: ") or student[7]
    email = input(f"Enter Email [{student[8]}]: ") or student[8]
    course = input(f"Enter Course [{student[9]}]: ") or student[9]
    year = input(f"Enter Year [{student[10]}]: ") or student[10]
    degree = input(f"Enter Degree [{student[11]}]: ") or student[11]

    try:
        cursor.execute('''
            UPDATE Student
            SET name = ?, age = ?, gender = ?, dob = ?, address = ?, phone = ?, email = ?, course = ?, year = ?, degree = ?
            WHERE student_id = ?
        ''', (name, age, gender, dob, address, phone, email, course, year, degree, student_id))
        conn.commit()
        print("Student updated successfully!\n")
    except Exception as e:
        print("Error updating student:", e)
    finally:
        conn.close()


def delete_student():
    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()
    student_id = input("Enter Student ID to delete: ")
    cursor.execute("SELECT * FROM Student WHERE student_id = ?", (student_id,))
    student = cursor.fetchone()

    if not student:
        print("Student not found.\n")
        conn.close()
        return

    confirm = input(f"Are you sure you want to delete student {student[2]}? (y/n): ").strip().lower()
    if confirm == 'y':
        try:
            cursor.execute("DELETE FROM Student WHERE student_id = ?", (student_id,))
            conn.commit()
            print("Student deleted successfully!\n")
        except Exception as e:
            print("Error deleting student:", e)
    conn.close()


def search_student():
    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()
    keyword = input("Enter Student ID or Name to search: ")
    cursor.execute("SELECT * FROM Student WHERE student_id = ? OR name LIKE ?", (keyword, f"%{keyword}%"))
    students = cursor.fetchall()
    conn.close()

    if not students:
        print("No matching student found.\n")
        return

    print("\n==== Search Results ====")
    for s in students:
        print(f"ID: {s[0]}, Student ID: {s[1]}, Name: {s[2]}, Age: {s[3]}, Gender: {s[4]}, Course: {s[9]}, Year: {s[10]}, Degree: {s[11]}")
    print()

def show_menu():
    while True:
        print("\n" + "=" * 50)
        print("          MAIN MENU          ")
        print("=" * 50)
        print("1. Add Student")
        print("2. View Student")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Search Student")
        print("6. Logout")
        print("=" * 50)

        choice = input("Enter Your Choice (1-6): ")
        if choice == '1':
            add_student()
        elif choice == '2':
            view_student()
        elif choice == '3':
            update_student()
        elif choice == '4':
            delete_student()
        elif choice == '5':
            search_student()
        elif choice == '6':
            print("Logging out...\n")
            break
        else:
            print("Invalid choice! Please try again.\n")

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')


def show_heading():
    print("=" * 50)
    print("Student Management System".center(50))
    print("=" * 50)
    print("\n")

def main():
    clear_screen()
    show_heading()
    initialize_database()
    create_admin_if_not_exists()

    while True:
        if admin_login():
            show_menu()
        else:
            break


if __name__ == "__main__":
    main()

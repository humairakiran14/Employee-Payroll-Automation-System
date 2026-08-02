from database.database import connect_database, backup_database
from services.security import hash_password
import sqlite3

def register_employee():
    
    connection = connect_database()
    cursor = connection.cursor()

    print("-" * 40)
    print("Register New Employee")
    print("-" * 40)

    username = input("Enter username: ")
    password = input("Enter password: ")
    role = "Employee"  # Set role as "Employee" for new employees

    full_name = input("Enter full name: ")
    department = input("Enter department: ")
    try:
        basic_salary = float(input("Enter basic salary: "))
        overtime_rate = float(input("Enter overtime rate: "))
    except ValueError:
        print("Basic salary and overtime rate must be numbers. Employee not registered.")
        cursor.close()
        connection.close()
        return

    try:
        # Insert user into Users table
        cursor.execute("""
            INSERT INTO Users (username, password, role)
            VALUES (?, ?, ?)
        """, (username, hash_password(password), role))
        user_id = cursor.lastrowid

        # Insert employee into Employees table
        cursor.execute("""
            INSERT INTO Employees (user_id, full_name, department, basic_salary, overtime_rate)
            VALUES (?, ?, ?, ?, ?)
        """, (user_id, full_name, department, basic_salary, overtime_rate))

        connection.commit()
        backup_database()
        print("Employee registered successfully!")
    except sqlite3.IntegrityError:
        connection.rollback()
        print(f"Username '{username}' already exists. Employee not registered.")
    finally:
        cursor.close()
        connection.close()


def view_employees():
    connection= connect_database()
    cursor=connection.cursor()

    print("-" * 40)
    print("EMPLOYEE LIST")
    print("-" * 40)
    cursor.execute("SELECT * FROM Employees")
    employees=cursor.fetchall()

    if not employees:
        print("There is no employee listed")
    else:
        print("REGISTERED EMPLOYEES:")
        for employee in employees:
            print(f"Employee ID: {employee[0]}")
            print(f"Full Name: {employee[2]}")
            print(f"Department: {employee[3]}")
            print(f"Basic Salary: {employee[4]}")
            print(f"Overtime Rate: {employee[5]}")
            print("-" * 40)

    cursor.close()
    connection.close()


def get_employee_by_user_id(user_id):
    connection = connect_database()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM Employees WHERE user_id = ?", (user_id,))
    employee = cursor.fetchone()
    cursor.close()
    connection.close()
    return employee




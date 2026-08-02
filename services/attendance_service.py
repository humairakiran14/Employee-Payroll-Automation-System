from datetime import datetime
from database.database import connect_database, backup_database
import sqlite3

def manage_attendance():
    
    connection = connect_database()
    cursor = connection.cursor()

    print("-" * 40)
    print("MANAGE ATTENDANCE ")
    print("-" * 40)

    try:
        employee_id = int(input("Enter Employee ID: "))
    except ValueError:
        print("Employee ID must be a number.")
        cursor.close()
        connection.close()
        return

    cursor.execute("SELECT employee_id FROM Employees WHERE employee_id = ?", (employee_id,))
    if cursor.fetchone() is None:
        print(f"No employee found with ID {employee_id}.")
        cursor.close()
        connection.close()
        return

    date = input("Enter Date (YYYY-MM-DD): ")
    try:
        datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        print("Date must be in YYYY-MM-DD format (e.g. 2026-07-30).")
        cursor.close()
        connection.close()
        return

    status = input("Enter Status (Present/Absent/Leave): ").strip().capitalize()
    if status not in ("Present", "Absent", "Leave"):
        print("Status must be Present, Absent, or Leave.")
        cursor.close()
        connection.close()
        return

    hours_worked = 0.0
    check_in_time = ""
    check_out_time = ""

    if status == "Present":
        check_in_time = input("Enter Check-in Time (HH:MM): ")
        check_out_time = input("Enter Check-out Time (HH:MM): ")
        try:
            check_in = datetime.strptime(check_in_time, "%H:%M")
            check_out = datetime.strptime(check_out_time, "%H:%M")
        except ValueError:
            print("Check-in/Check-out time must be in HH:MM format (e.g. 09:00).")
            cursor.close()
            connection.close()
            return

        if check_out <= check_in:
            print("Check-out time must be after check-in time.")
            cursor.close()
            connection.close()
            return

        hours_worked = (check_out - check_in).seconds / 3600

    try:
        cursor.execute(""" 
        INSERT INTO Attendance (employee_id,date,check_in_time,check_out_time ,hours_worked,status)
        VALUES (?,?,?,?,?,?)
        """, (employee_id,
              date,
              check_in_time,
              check_out_time,
              hours_worked,
              status)
        )
        connection.commit()
        print("-" * 40)
        print("Attendance managed successfully")
        print("-" * 40)
        backup_database()
    except sqlite3.IntegrityError:
        connection.rollback()
        print(f"Attendance for employee {employee_id} on {date} is already recorded.")
    finally:
        cursor.close()
        connection.close()


def view_attendance_for_employee(employee_id):
    connection = connect_database()
    cursor = connection.cursor()
    cursor.execute("""
        SELECT date, status, hours_worked
        FROM Attendance
        WHERE employee_id = ?
        ORDER BY date
    """, (employee_id,))
    rows = cursor.fetchall()
    cursor.close()
    connection.close()
    return rows
    


from database.database import connect_database, backup_database
import sqlite3

STANDARD_WORKING_DAYS = 26  # assumed working days per month, used for per-day deduction rate

def calculate_payroll():
    connection = connect_database()
    cursor = connection.cursor()
    
    print("-" * 40)
    print("Calculate Payroll")
    print("-" * 40)

    try:
        employee_id = int(input("Enter Employee ID: "))
    except ValueError:
        print("Employee ID must be a number.")
        cursor.close()
        connection.close()
        return

    month = input("Enter Month (YYYY-MM, e.g. 2026-07): ").strip()

    cursor.execute("""
    SELECT basic_salary,overtime_rate
    FROM Employees WHERE 
    employee_id=?
     """ ,
    (employee_id,))
    employee=cursor.fetchone()

    if employee is None:
        print("There is no employee listed")
        cursor.close()
        connection.close()
        return

    # Only pull attendance rows that fall inside the requested month
    # (previous version pulled the employee's ENTIRE attendance history here)
    cursor.execute("""
    SELECT hours_worked, status
    FROM Attendance
    WHERE employee_id = ? AND date LIKE ?
    """, (employee_id, f"{month}%"))

    attendance = cursor.fetchall()
    if not attendance:
      print("No attendance record found for that month.")
      cursor.close()
      connection.close()
      return

    total_overtime_hours = 0.0
    absent_days = 0
    # NOTE: the previous version put "if hours_worked > 8" OUTSIDE this loop,
    # so it only ever checked the last attendance row instead of summing every day.
    for hours_worked, status in attendance:
        if status == "Present" and hours_worked > 8:
            total_overtime_hours += (hours_worked - 8)
        if status == "Absent":
            absent_days += 1

    basic_salary = employee[0]
    overtime_rate = employee[1]
    per_day_rate = basic_salary / STANDARD_WORKING_DAYS
    deductions = round(absent_days * per_day_rate, 2)
    overtime_pay = round(total_overtime_hours * overtime_rate, 2)
    # NOTE: the previous version had "net_salary = basic_salary * overtime_pay",
    # which multiplied instead of adding overtime and subtracting deductions.
    net_salary = round(basic_salary - deductions + overtime_pay, 2)

    try:
        cursor.execute("""
        INSERT INTO Payroll
        (employee_id, month, basic_salary, overtime_hours, overtime_pay, deductions, net_salary)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        employee_id,
        month,
        basic_salary,
        total_overtime_hours,
        overtime_pay,
        deductions,
        net_salary
        ))
        connection.commit()

        print("-" * 40)
        print("Payroll Generated Successfully!")
        print("-" * 40)
        print(f"Employee ID     : {employee_id}")
        print(f"Month           : {month}")
        print(f"Basic Salary    : {basic_salary}")
        print(f"Absent Days     : {absent_days}")
        print(f"Deductions      : {deductions}")
        print(f"Overtime Hours  : {total_overtime_hours}")
        print(f"Overtime Pay    : {overtime_pay}")
        print(f"Net Salary      : {net_salary}")
        print("-" * 40)
        backup_database()
    except sqlite3.IntegrityError:
        connection.rollback()
        print(f"Payroll for employee {employee_id} for {month} has already been generated.")
    finally:
        cursor.close()
        connection.close()


def calculate_payroll_for(employee_id, month):
    """Same calculation as calculate_payroll(), but callable directly
    (used by the employee self-service payslip view) instead of reading input()."""
    connection = connect_database()
    cursor = connection.cursor()

    cursor.execute("SELECT basic_salary, overtime_rate FROM Employees WHERE employee_id=?", (employee_id,))
    employee = cursor.fetchone()
    if employee is None:
        cursor.close()
        connection.close()
        return None

    cursor.execute("""
        SELECT hours_worked, status FROM Attendance
        WHERE employee_id = ? AND date LIKE ?
    """, (employee_id, f"{month}%"))
    attendance = cursor.fetchall()
    cursor.close()
    connection.close()

    if not attendance:
        return {"employee_id": employee_id, "month": month, "no_data": True}

    total_overtime_hours = 0.0
    absent_days = 0
    for hours_worked, status in attendance:
        if status == "Present" and hours_worked > 8:
            total_overtime_hours += (hours_worked - 8)
        if status == "Absent":
            absent_days += 1

    basic_salary, overtime_rate = employee
    per_day_rate = basic_salary / STANDARD_WORKING_DAYS
    deductions = round(absent_days * per_day_rate, 2)
    overtime_pay = round(total_overtime_hours * overtime_rate, 2)
    net_salary = round(basic_salary - deductions + overtime_pay, 2)

    return {
        "employee_id": employee_id, "month": month, "basic_salary": basic_salary,
        "absent_days": absent_days, "deductions": deductions,
        "overtime_hours": total_overtime_hours, "overtime_pay": overtime_pay,
        "net_salary": net_salary, "no_data": False,
    }
      
    
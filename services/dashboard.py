from services.employee_service import register_employee, view_employees, get_employee_by_user_id
from services.attendance_service import manage_attendance, view_attendance_for_employee
from services.payroll_service import calculate_payroll, calculate_payroll_for
from services.report_service import export_reports, generate_monthly_reports


def admin_dashboard():
    # NOTE: the previous version only showed this menu ONCE (no loop), so the
    # program exited after a single action. It also called generate_monthly_reports()
    # and logout() without importing them, which crashed the program on options 5 and 8.
    while True:
        print("-" * 40)
        print("Welcome to the Admin Dashboard!")
        print("-" * 40)
        print("1. Register Employee")
        print("2. View Employees")
        print("3. Manage attendance")
        print("4. Calculate Payroll")
        print("5. Generate monthly reports")
        print("6. Export Reports")
        print("7. Exit")
        print("8. Logout")
        print("-" * 40)

        choice = input("Enter your choice (1-8): ")

        if choice == "1":
            register_employee()
        elif choice == "2":
            view_employees()
        elif choice == "3":
            manage_attendance()
        elif choice == "4":
            calculate_payroll()
        elif choice == "5":
            generate_monthly_reports()
        elif choice == "6":
            export_reports()
        elif choice == "7":
            print("Exiting program. Goodbye!")
            return "exit"
        elif choice == "8":
            print("Logging out...")
            return "logout"
        else:
            print("Invalid choice. Please try again.")


def employee_dashboard(user):
    # user is the row returned by login(): (user_id, username, password, role)
    user_id = user[0]
    employee = get_employee_by_user_id(user_id)

    if employee is None:
        print("No employee profile is linked to this account. Contact your admin.")
        return "logout"

    employee_id = employee[0]
    full_name = employee[2]

    while True:
        print("-" * 40)
        print(f"Welcome, {full_name}!")
        print("-" * 40)
        print("1. View My Attendance")
        print("2. View My Payslip")
        print("3. Logout")
        print("-" * 40)

        choice = input("Enter your choice (1-3): ")

        if choice == "1":
            records = view_attendance_for_employee(employee_id)
            if not records:
                print("No attendance records found.")
            else:
                for date, status, hours_worked in records:
                    print(f"{date} | {status} | {hours_worked} hrs")
        elif choice == "2":
            month = input("Enter Month (YYYY-MM, e.g. 2026-07): ").strip()
            result = calculate_payroll_for(employee_id, month)
            if result is None or result.get("no_data"):
                print("No attendance record found for that month.")
            else:
                print("-" * 40)
                print(f"Month           : {result['month']}")
                print(f"Basic Salary    : {result['basic_salary']}")
                print(f"Absent Days     : {result['absent_days']}")
                print(f"Deductions      : {result['deductions']}")
                print(f"Overtime Hours  : {result['overtime_hours']}")
                print(f"Overtime Pay    : {result['overtime_pay']}")
                print(f"Net Salary      : {result['net_salary']}")
                print("-" * 40)
        elif choice == "3":
            print("Logging out...")
            return "logout"
        else:
            print("Invalid choice. Please try again.")
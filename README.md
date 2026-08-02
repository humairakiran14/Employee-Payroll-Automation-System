# Employee Attendance & Payroll Automation System

A Python console application that manages employee logins, tracks daily attendance,
automatically calculates salary and overtime, and generates monthly payroll reports
that can be exported as CSV and PDF.

Built as part of the Python Development Internship at Aptura Tech Solutions (Batch 02, Week 3).

## Features

- **Role-based login** — Admin and Employee accounts log in through the same screen; passwords are hashed, never stored as plain text.
- **Attendance Management** — Mark employees Present, Absent, or Leave for a given date. Hours worked are calculated automatically from check-in/check-out time. Duplicate entries for the same employee and date are blocked.
- **Salary Calculation** — Automatic deduction for absent days, based on a standard 26-day working month.
- **Overtime Calculation** — Any hours worked beyond 8 hours a day are automatically counted as overtime and paid at the employee's overtime rate.
- **Monthly Report Generation** — View a consolidated payroll report for any month.
- **Export Reports** — Save monthly reports as CSV and/or PDF.
- **Employee self-service** — Employees can log in to view their own attendance history and payslip (read-only).
- **Reliability** — Invalid input is caught and rejected with a clear message instead of crashing. The database automatically backs itself up and can restore itself if the database file becomes corrupted.

## Tech Stack

- Python 3
- SQLite3 (built-in, file-based database)
- `hashlib` for password hashing
- `reportlab` for PDF report generation

## Project Structure

```
EEAPMS/
├── main.py                       # Entry point — login loop, routes to Admin/Employee dashboard
├── database/
│   ├── database.py                # DB connection, backup, restore, integrity check
│   └── schema.py                   # Creates the Users, Employees, Attendance, Payroll tables
├── services/
│   ├── security.py                 # Password hashing
│   ├── auth_service.py              # Login + default admin creation
│   ├── employee_service.py          # Register/view employees
│   ├── attendance_service.py        # Mark/view attendance
│   ├── payroll_service.py           # Salary + overtime calculation
│   ├── report_service.py            # Monthly report + CSV/PDF export
│   └── dashboard.py                 # Admin and Employee menus
├── reports/                       # Generated CSV/PDF reports land here
└── README.md
```

## Getting Started

### 1. Install requirements

```bash
pip install reportlab
```

### 2. Run the program

```bash
python main.py
```

A `payroll.db` SQLite database is created automatically on first run, along with a
default admin account:

```
Username: admin
Password: admin123
```

### 3. Using the system

- Log in as **admin** to register employees, mark attendance, calculate payroll, and generate/export reports.
- Each employee you register can log in with their own username/password to view their own attendance and payslip.

## Admin Menu

```
1. Register Employee
2. View Employees
3. Manage Attendance
4. Calculate Payroll
5. Generate Monthly Reports
6. Export Reports (CSV/PDF)
7. Exit
8. Logout
```

## Employee Menu

```
1. View My Attendance
2. View My Payslip
3. Logout
```

## Notes

- Standard working days per month (26) and the daily overtime threshold (8 hours) are configured as constants in `payroll_service.py` / `attendance_service.py`.
- Generated files (`payroll.db`, `payroll_backup.db`, and everything in `reports/`) are created at runtime and are not meant to be pre-populated in the repository.

## Author

Humaira — Python Development Intern, Aptura Tech Solutions (Batch 02)

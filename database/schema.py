from database.database  import connect_database



def create_tables(): 
    connection=connect_database()
    cursor=connection.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Users(
            user_id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE,
            password TEXT,
            role TEXT
        )
    """)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Employees(
            employee_id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            full_name TEXT,
            department TEXT,
            basic_salary REAL,
            overtime_rate REAL,
            FOREIGN KEY (user_id) REFERENCES Users(user_id)
        )
    """)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Attendance(
            attendance_id INTEGER PRIMARY KEY AUTOINCREMENT,
            employee_id INTEGER,
            date TEXT,
            check_in_time TEXT,
            check_out_time TEXT,
            hours_worked REAL,
            status TEXT,
            UNIQUE(employee_id, date),
            FOREIGN KEY (employee_id) REFERENCES Employees(employee_id)
        )
    """)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Payroll(
            payroll_id INTEGER PRIMARY KEY AUTOINCREMENT,
            employee_id INTEGER,
            month TEXT,
            basic_salary REAL,
            overtime_hours REAL,
            overtime_pay REAL,
            deductions REAL,
            net_salary REAL,
            UNIQUE(employee_id, month),
            FOREIGN KEY (employee_id) REFERENCES Employees(employee_id)
        )
    """)
    connection.commit()
    #save the changes and close the connection
    connection.close()
    #end of the function



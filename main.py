from database.schema import create_tables
from database.database import is_database_healthy, restore_from_backup, backup_database
from services.auth_service import login, create_default_admin
from services.dashboard import admin_dashboard, employee_dashboard

# If the database file exists but is corrupted, restore it from the last backup
if not is_database_healthy():
    print("Database file looks damaged, restoring from backup...")
    if restore_from_backup():
        print("Database restored successfully.")
    else:
        print("No backup found, a fresh database will be created.")

create_tables()
create_default_admin()
backup_database()
print("-" * 40)
print("Database and tables created successfully.")
print("-" * 40)

# NOTE: the previous version called admin_dashboard() unconditionally, even when
# login() returned None (failed login) -- anyone could reach the admin menu.
MAX_LOGIN_ATTEMPTS = 3

while True:
    attempts = 0
    user = None
    while attempts < MAX_LOGIN_ATTEMPTS:
        user = login()
        if user is not None:
            break
        attempts += 1
        print(f"{MAX_LOGIN_ATTEMPTS - attempts} attempt(s) remaining.")

    if user is None:
        print("Too many failed attempts. Exiting.")
        break

    role = user[3]
    if role == "admin":
        result = admin_dashboard()
    else:
        result = employee_dashboard(user)

    if result == "exit":
        break
    # result == "logout" falls through and loops back to login()
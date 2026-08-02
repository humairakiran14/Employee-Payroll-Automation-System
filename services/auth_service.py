from database.database import connect_database
from services.security import hash_password

def create_default_admin():
    connection=connect_database()
    cursor=connection.cursor()
    # Check if the default admin user already exists
    cursor.execute("SELECT * FROM Users WHERE username = ?", ("admin",))
    existing_admin = cursor.fetchone()
    if existing_admin is None:
        # Insert the default admin user into the Users table
        cursor.execute("INSERT INTO Users (username, password, role) VALUES (?, ?, ?)",
                        ("admin", hash_password("admin123"), "admin"))
        connection.commit()
        print("Default admin user created successfully.")
    else:
        print("Default admin user already exists.")
    connection.close()


def login():
    username=input("Enter your username: ")
    password=input("Enter your password: ")
    connection=connect_database()
    cursor=connection.cursor()

    cursor.execute("SELECT * FROM Users WHERE username=? AND password=?",
                    (username, hash_password(password)))
    user=cursor.fetchone()
    connection.close()
    if user:
        print("-" *40)
        print("login successfull")
        print("-" *40)
        return user
    else:
        print("Invalid username or password.")
        return None
    



    
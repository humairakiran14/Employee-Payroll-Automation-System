import sqlite3
import shutil
import os

DB_FILE = "payroll.db"
BACKUP_FILE = "payroll_backup.db"

def connect_database():
    connection=sqlite3.connect(DB_FILE, timeout=10)
    connection.execute("PRAGMA busy_timeout = 10000")
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


def backup_database():
    """Copies the live database to a backup file. Called after important writes
    so a corrupted database can be restored instead of losing all data."""
    try:
        if os.path.exists(DB_FILE):
            shutil.copyfile(DB_FILE, BACKUP_FILE)
    except OSError as e:
        print(f"Warning: could not create backup ({e})")


def restore_from_backup():
    """Restores the database from the last good backup."""
    if os.path.exists(BACKUP_FILE):
        shutil.copyfile(BACKUP_FILE, DB_FILE)
        return True
    return False


def is_database_healthy():
    """Checks if the database file is readable and not corrupted."""
    try:
        connection = sqlite3.connect(DB_FILE, timeout=5)
        result = connection.execute("PRAGMA integrity_check").fetchone()
        connection.close()
        return result is not None and result[0] == "ok"
    except sqlite3.Error:
        return False

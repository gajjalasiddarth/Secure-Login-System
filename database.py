import sqlite3


def create_database():

    # Connect to SQLite database
    conn = sqlite3.connect("users.db")

    cursor = conn.cursor()

    # Create users table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        email TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL,
        created_at TEXT NOT NULL
    )
    """)

    conn.commit()
    conn.close()

    print("Database Created Successfully")


# Run only when this file is executed directly
if __name__ == "__main__":
    create_database()
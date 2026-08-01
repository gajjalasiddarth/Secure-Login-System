import sqlite3

# Connect to database
conn = sqlite3.connect("users.db")
cursor = conn.cursor()

try:
    # Fetch all users
    cursor.execute("SELECT * FROM users")
    users = cursor.fetchall()

    if users:
        print("\n===== Registered Users =====\n")

        for user in users:
            print(f"ID         : {user[0]}")
            print(f"Username   : {user[1]}")
            print(f"Email      : {user[2]}")
            print(f"Password   : {user[3]}")
            print(f"Created At : {user[4]}")
            print("-" * 40)

    else:
        print("No users found in the database.")

except sqlite3.Error as e:
    print("Database Error:", e)

finally:
    conn.close()
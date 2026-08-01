import sqlite3
import bcrypt
from datetime import datetime

DATABASE = "users.db"


# ---------------- REGISTER USER ---------------- #

def register_user(username, email, password):

    try:
        conn = sqlite3.connect(DATABASE)
        cursor = conn.cursor()

        # Check if username or email already exists
        cursor.execute(
            """
            SELECT * FROM users
            WHERE username = ? OR email = ?
            """,
            (username, email)
        )

        if cursor.fetchone():
            conn.close()
            return False

        # Hash password
        hashed_password = bcrypt.hashpw(
            password.encode("utf-8"),
            bcrypt.gensalt()
        ).decode("utf-8")

        # Insert new user
        cursor.execute(
            """
            INSERT INTO users(username, email, password, created_at)
            VALUES (?, ?, ?, ?)
            """,
            (
                username,
                email,
                hashed_password,
                datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            )
        )

        conn.commit()
        conn.close()

        return True

    except Exception as e:
        print("Registration Error:", e)
        return False


# ---------------- LOGIN USER ---------------- #

def login_user(username, password):

    try:
        conn = sqlite3.connect(DATABASE)
        cursor = conn.cursor()

        cursor.execute(
            """
            SELECT password
            FROM users
            WHERE username = ?
            """,
            (username,)
        )

        user = cursor.fetchone()

        conn.close()

        if user is None:
            return False

        stored_password = user[0]

        if bcrypt.checkpw(
            password.encode("utf-8"),
            stored_password.encode("utf-8")
        ):
            return True

        return False

    except Exception as e:
        print("Login Error:", e)
        return False
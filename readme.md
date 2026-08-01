# Secure Login System

A secure login application developed using **Python, Tkinter, SQLite, and bcrypt**.  
The system provides secure user registration, login authentication, password hashing, and session management.

## Features

- User Registration
- Secure Login
- Password Hashing using bcrypt
- Input Validation
- SQL Injection Protection
- Session Management
- Logout Functionality
- User-friendly GUI

## Technologies Used

- Python
- Tkinter
- SQLite
- bcrypt

## Project Structure

```
Secure Login System/
│
├── gui.py
├── auth.py
├── database.py
├── session.py
├── check_users.py
├── users.db
├── requirements.txt
└── README.md
```

## Installation

Install required packages:

```bash
pip install -r requirements.txt
```

## Run Project

Create database:

```bash
python database.py
```

Run application:

```bash
python gui.py
```

## Security Features

- Passwords are stored using bcrypt hashing.
- SQL injection is prevented using parameterized queries.
- User input is validated before processing.
- Logout securely ends the user session.

## Author

**Siddarth Gajjala**

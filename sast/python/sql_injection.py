"""Sample vulnerable Python code for SAST scanner testing."""
import sqlite3


def get_user(username):
    """SQL Injection vulnerability - user input directly in query."""
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    # Vulnerable: string concatenation in SQL query
    query = "SELECT * FROM users WHERE username = '" + username + "'"
    cursor.execute(query)
    return cursor.fetchone()


def unsafe_eval(user_input):
    """Code injection vulnerability - eval on user input."""
    return eval(user_input)


def unsafe_exec(code_string):
    """Code injection vulnerability - exec on user input."""
    exec(code_string)

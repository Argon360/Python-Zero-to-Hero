# Exercise: Secure Coding
import sqlite3

def get_user_unsafe(username):
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    # VULNERABLE: SQL Injection possible
    query = f"SELECT * FROM users WHERE username = '{username}'"
    cursor.execute(query)
    return cursor.fetchone()

def get_user_safe(username):
    # TODO: Rewrite this function to use parameterized queries (?)
    # to prevent SQL injection.
    pass

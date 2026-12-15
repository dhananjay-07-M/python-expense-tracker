
import sqlite3

DB_NAME = "expenses.db"


def connect():
    conn = sqlite3.connect(DB_NAME)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT NOT NULL,
            category TEXT NOT NULL,
            description TEXT,
            amount REAL NOT NULL
        )
    """)

    conn.commit()
    return conn


def add_expense(date, category, description, amount):
    conn = connect()

    try:
        conn.execute("""
            INSERT INTO expenses (date, category, description, amount)
            VALUES (?, ?, ?, ?)
        """, (date, category, description, amount))

        conn.commit()

    finally:
        conn.close()


def get_all():
    conn = connect()

    try:
        cursor = conn.execute("""
            SELECT date, category, description, amount
            FROM expenses
            ORDER BY date
        """)

        return cursor.fetchall()

    finally:
        conn.close()


def totals_by_category(month=None):
    conn = connect()

    try:
        if month:
            cursor = conn.execute("""
                SELECT category, SUM(amount)
                FROM expenses
                WHERE date LIKE ?
                GROUP BY category
            """, (month + "%",))

        else:
            cursor = conn.execute("""
                SELECT category, SUM(amount)
                FROM expenses
                GROUP BY category
            """)

        return cursor.fetchall()

    finally:
        conn.close()

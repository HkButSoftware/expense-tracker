import psycopg
import os

def connect():
    return psycopg.connect(os.environ["DATABASE_URL"])

def create_table():
    with connect() as conn: # connects to the expenses database
        conn.execute("""
            CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
            amount_halalas INTEGER NOT NULL,
            category TEXT NOT NULL,
            date TEXT NOT NULL)
            """)
     # triple " for multi line strings, id key is a unique id, doesn't change after created


def save_expense(amount_halalas, category, date):
    with connect() as conn: # connects to the expenses database
        conn.execute("INSERT INTO expenses (amount_halalas, category, date) VALUES (%s, %s, %s)", 
            (amount_halalas, category, date)) 
    # the %s will pass my values seperately 
    # from the query so inputs with ' or SQL injections don't break the database


def get_expenses():
    with connect() as conn: # connects to the expenses database
        rows = conn.execute(
        "SELECT id, date, category, amount_halalas FROM expenses"
        ).fetchall() # fetchall will get all the selected items as a list of tuples 
    return rows


def delete_expense(expense_id):
    with connect() as conn: # connects to the expenses database
        cursor = conn.execute("DELETE FROM expenses WHERE id = %s", (expense_id,))
        deleted = cursor.rowcount > 0
    return deleted


def get_totals():
    with connect() as conn: # connects to the expenses database
        rows = conn.execute("SELECT category, SUM(amount_halalas) FROM expenses GROUP BY category").fetchall()
    return rows
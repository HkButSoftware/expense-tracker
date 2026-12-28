import sqlite3

DB_PATH = "expenses.db"

def create_table():
    conn = sqlite3.connect(DB_PATH) # connects to the expenses database
    conn.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
        id INTEGER PRIMARY KEY,
        amount_halalas INTEGER NOT NULL,
        category TEXT NOT NULL,
        date TEXT NOT NULL
        )    
    """) # triple " for multi line strings, INTEGER PRIMARY KEY is unique id, doesn't change after created
    conn.commit() # saves changes
    conn.close() # closes connection to database


def save_expense(amount_halalas, category, date):
    conn = sqlite3.connect(DB_PATH)
    conn.execute(
        "INSERT INTO expenses (amount_halalas, category, date) VALUES (?, ?, ?)",
        (amount_halalas, category, date), # the ? will pass my values seperately 
        # from the query so inputs with ' or SQL injections don't break the database
    )
    conn.commit()
    conn.close()


def get_expenses():
    conn = sqlite3.connect(DB_PATH)
    rows = conn.execute(
        "SELECT id, date, category, amount_halalas FROM expenses"
    ).fetchall() # fetchall will get all the selected items as a list of tuples 
    conn.close()
    return rows


def delete_expense(expense_id):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM expenses WHERE id = ?", (expense_id,))
    deleted = cursor.rowcount > 0
    conn.commit()
    conn.close()
    return deleted


def get_totals():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    rows = cursor.execute("SELECT category, SUM(amount_halalas) FROM expenses GROUP BY category").fetchall()
    conn.close()
    return rows
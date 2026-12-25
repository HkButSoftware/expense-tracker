from datetime import datetime
import sqlite3
import math

def create_table():
    conn = sqlite3.connect("expenses.db") # connects to the expenses database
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


def add_expense():
    amount = read_amount()
    category = read_category()
    date = read_date()

    amount_halalas = round(amount * 100)
    save_expense(amount_halalas, category, date)


def save_expense(amount_halalas, category, date):
    conn = sqlite3.connect("expenses.db")
    conn.execute(
        "INSERT INTO expenses (amount_halalas, category, date) VALUES (?, ?, ?)",
        (amount_halalas, category, date), # the ? will pass my values seperately 
        # from the query so inputs with ' or SQL injections don't break the database
    )
    conn.commit()
    conn.close()


def read_amount():
    while True:
        try:
            amount = float(input("Enter amount: "))
            if not math.isfinite(amount) or amount < 0:
                print("Number must be a valid non negative finite number.")
            else:
                return amount
        except ValueError:
            print("Amount must be a number.")


def read_category():
    while True:
        category = input("Enter category: ").strip().title()
        if not category:
            print("Category must not be blank.")
        else:
            return category


def read_date():
    while True:
        date = input("Enter date (YYYY-MM-DD): ").strip()
        try:
            datetime.strptime(date, "%Y-%m-%d") # compares date against given format
            return date # only reaches here if date format is correct
        except ValueError:
            print("Invalid date, try again.")


def read_id():
    while True:
        try:
            expense_id = int(input("Enter ID (0 to return): "))
            if expense_id < 0:
                print("ID must be positive number.")
            else:
                return expense_id
        except ValueError:
            print("ID must be a number.")


def list_expenses():
    conn = sqlite3.connect("expenses.db")
    rows = conn.execute(
        "SELECT id, date, category, amount_halalas FROM expenses"
    ).fetchall() # fetchall will get all the selected items as a list of tuples 
    conn.close()
    if not rows:
        print("No expenses yet.")
        return 
    for expense_id, date, category, amount_halalas in rows:
        print(f"{expense_id}. Category: {category}, Amount: {amount_halalas / 100:.2f} SAR, Date: {date}")


def delete_expense():
    expense_id = read_id()
    if expense_id == 0:
        return
    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()
    cursor.execute("DELETE FROM expenses WHERE id = ?", (expense_id,))
    if cursor.rowcount == 0:
        print("Expense does not exist.")
    else:
        print("Expense deleted successfully.")
    conn.commit()
    conn.close()


def show_totals():
    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()
    rows = cursor.execute("SELECT category, SUM(amount_halalas) FROM expenses GROUP BY category").fetchall()
    conn.close()
    
    grand_total = 0
    for category, total in rows:
        grand_total += total
        print(f"{category}: {total / 100:.2f} SAR")
    print(f"Grand total: {grand_total / 100:.2f}")
    

def main():
    create_table()
    while True:
        choice = input("1) Add,  2) List,  3) Delete, 4) Total expenses, 5) Quit: ")
        # call the right function, or break
        if choice == "1":
            add_expense()
        elif choice == "2":
            list_expenses()
        elif choice == "3":
            delete_expense()
        elif choice == "4":
            show_totals()
        elif choice == "5":
            break
        else:
            print("Invalid choice, enter 1, 2, 3, 4 or 5.")


if __name__ == "__main__":
    main()
from datetime import datetime
import sqlite3

def create_table():
    conn = sqlite3.connect("expenses.db") # connects to the expenses database
    conn.execute("""
        CREATE TABLE IF NOT EXISTS books (
        id INTEGER PRIMARY KEY,
        amount_halalas INTEGER NOT NULL,
        category TEXT NOT NULL,
        date TEXT NOT NULL
        )    
    """) # triple " for multi line strings, INTEGER PRIMARY KEY is unique id, doesn't change after created
    conn.commit() # saves changes
    conn.close() # closes connection to database

def add_expense(expenses):
    create_table()
    while True:
        try:
            amount = float(input("Enter amount: "))
            break
        except ValueError:
            print("Amount must be a number.")

    category = input("Enter category: ").strip().title()
    while True:
        date = input("Enter date (YYYY-MM-DD): ").strip()
        try:
            datetime.strptime(date, "%Y-%m-%d") # compares date against given format
            break # only reaches here if date format is correct
        except ValueError:
            print("Invalid date, try again.")

    dictionary = {"amount": amount, "category": category, "date": date}
    expenses.append(dictionary)

def list_expenses(expenses):
    if not expenses:
        print("No expenses yet.")
        return 
    for expense in expenses:
        print(f"Category: {expense["category"]}, Amount: {expense["amount"]:.2f} SAR, Date: {expense["date"]}")
    return

def main():
    expenses = []
    while True:
        choice = input("1) Add  2) List  3) Quit: ")
        # call the right function, or break
        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            list_expenses(expenses)
        elif choice == "3":
            break
        else:
            print("Invalid choice, enter 1, 2 or 3.")

if __name__ == "__main__":
    main()
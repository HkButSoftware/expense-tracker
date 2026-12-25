import database
from datetime import datetime
import math

def add_expense():
    amount = read_amount()
    category = read_category()
    date = read_date()

    amount_halalas = round(amount * 100)
    database.save_expense(amount_halalas, category, date)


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
    

def show_totals():
    rows = database.get_totals()
    grand_total = 0
    for category, total in rows:
        grand_total += total
        print(f"{category}: {total / 100:.2f} SAR")
    print(f"Grand total: {grand_total / 100:.2f}")


def handle_delete():
    expense_id = read_id()
    if expense_id == 0:
        return
    if database.delete_expense(expense_id):
        print("Expense deleted successfully.")
    else:
        print("Expense does not exist.")


def list_expenses():
    rows = database.get_expenses()
    if not rows:
        print("No expenses yet.")
        return
    
    for expense_id, date, category, amount_halalas in rows:
        print(f"{expense_id}: Category: {category}, Amount: {amount_halalas / 100:.2f} SAR, on {date}")
        

def main():
    database.create_table()
    while True:
        choice = input("1) Add,  2) List,  3) Delete, 4) Total expenses, 5) Quit: ")
        # call the right function, or break
        if choice == "1":
            add_expense()
        elif choice == "2":
            list_expenses()
        elif choice == "3":
            handle_delete()
        elif choice == "4":
            show_totals()
        elif choice == "5":
            break
        else:
            print("Invalid choice, enter 1, 2, 3, 4 or 5.")


if __name__ == "__main__":
    main()
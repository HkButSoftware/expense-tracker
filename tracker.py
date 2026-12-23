def add_expense(expenses):

    pass  # ask for amount, category, date; append a dictionary

def list_expenses(expenses):
    pass  # print each expense on its own line

def main():
    expenses = []
    while True:
        choice = input("1) Add  2) List  3) Quit: ")
        # call the right function, or break
        if choice == "1":
            pass
        elif choice == "2":
            pass
        elif choice == "3":
            break
        else:
            print("Invalid choice, enter 1, 2 or 3.")

if __name__ == "__main__":
    main()
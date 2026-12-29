# Expense Tracker

A Python expense tracker for adding, listing and deleting expenses
and viewing totals by category. It has a CLI app and an API,
which share the same SQLite database.

## Setup

```
git clone https://github.com/hkbutsoftware/expense-tracker.git
cd expense-tracker
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Running the CLI

```
python cli.py
```

Choose an option from the menu, for example:

```
1) Add,  2) List,  3) Delete, 4) Total expenses, 5) Quit: 1
Enter amount: 25.00
Enter category: food
Enter date (YYYY-MM-DD): 2026-02-12
```

## Running the API

Command to run the API:
`fastapi dev api.py`
Then open: `http://127.0.0.1:8000/docs`.

## Running the tests

To run all the tests in test_database.py and test_api.py:
```
python -m pytest -v
```

## API routes

| Method | Path | What it does |
|---|---|---|
| GET | /expenses | Lists all expenses |
| GET | /totals | Lists total expenses by category |
| POST | /expenses | Saves an expense in the database |
| DELETE | /expenses/{expense_id} | Deletes an expense given the ID |
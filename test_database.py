import database 

    # tmp_path gives you the path to a new empty folder made for this one test
    # monkeypatch lets you change something during a test, and undoes the change when the test ends
    # ask for both helpers, u get what u ask for
    # to run all tests run in terminal: python -m pytest -v   
def test_saved_expense_is_returned(tmp_path, monkeypatch): 
    # monkeypatch makes a temporary change thats over when the test is, set attribute means changing a variable
    # belonging to an object 
    # 1st arg is database is where the variable lives (my module) 
    # 2nd arg is the variable thats to be changed
    # 3rd arg is the new variable, / doesn't divide, it joins a folder and file name
    monkeypatch.setattr(database, "DB_PATH", tmp_path / "test.db") 

    database.create_table() # creating the table
    database.save_expense(1999, "Food", "2026-12-26") # halalas, category and date

    assert database.get_expenses() == [(1, "2026-12-26", "Food", 1999)] # check the row


def test_delete_existing_expense(tmp_path, monkeypatch):
    monkeypatch.setattr(database, "DB_PATH", tmp_path / "test.db")

    database.create_table()
    database.save_expense(1999, "Food", "2026-12-26")
    # first check is to see if something is deleted, second is to make sure the list is empty after
    # this is incase delete returns true but the deletion is not committed 
    assert database.delete_expense(1)
    assert database.get_expenses() == []


def test_delete_missing_expense(tmp_path, monkeypatch):
    monkeypatch.setattr(database, "DB_PATH", tmp_path / "test.db")

    database.create_table()
    database.save_expense(1999, "Food", "2026-12-26")

    assert not database.delete_expense(2)
    assert database.get_expenses() == [(1, "2026-12-26", "Food", 1999)]


def test_totals_by_category(tmp_path, monkeypatch):
    monkeypatch.setattr(database, "DB_PATH", tmp_path / "test.db")
    
    database.create_table()
    database.save_expense(1000, "Food", "2025-11-23")
    database.save_expense(1500, "Food", "2024-05-13")
    database.save_expense(500, "Games", "2026-12-26")
    database.save_expense(500, "Games", "2026-12-26")

    assert sorted(database.get_totals()) == [("Food", 2500), ("Games", 1000)]

from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException
from typing import Annotated
from pydantic import BaseModel, Field, StringConstraints
import database
import datetime


# Runs startup code before yield, then shutdown/cleanup code after yield
@asynccontextmanager
async def lifespan(app):
    database.create_table()
    yield

# creating an app object, this first lifespan is a kwarg
app = FastAPI(lifespan=lifespan)

# Blueprint + runtime validator for incoming expense payloads;
# invalid inputs raise Pydantic's ValidationError (422 in FastAPI).
class NewExpense(BaseModel):
    # field is the parameters by which an amount is valid, (le is less or equal to)
    amount: float = Field(gt=0, le=1_000_000, allow_inf_nan=False)
    # Annotated + StringConstraints: static checkers see str;
    # Pydantic enforces trimming and min_length at runtime.
    category: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]
    # date is a correct date ("2026-12-29")
    date: datetime.date

# POST /expenses: multiply by 100 because amount is in halalas
# 201 is request succeeded and server created one or more resources as a result
@app.post("/expenses", status_code=201)
def add_expense(expense: NewExpense):
    database.save_expense(
        round(expense.amount * 100),
        expense.category.title(),
        # iso turns the date back into YYYY-MM-DD Format
        expense.date.isoformat(),
    )
    return {"message": "Expense added"}


# DELETE /expenses, 204 is success, no content
@app.delete("/expenses/{expense_id}", status_code=204)
def delete_expense(expense_id: int):
    if not database.delete_expense(expense_id):
        raise HTTPException(status_code=404, detail="Expense not found")    


# GET /expenses: DB stores amounts in minor units (e.g., halalas), so divide by 100 on output
@app.get("/expenses")
def list_expenses():
    rows = database.get_expenses()
    return [
        {"id": i, "date": d, "category": c, "amount": a / 100}
        for i, d, c, a in rows
    ]


@app.get("/totals")
def get_totals():
    rows = database.get_totals()
    # total is in halalas
    return [
        {"category": c, "total": t / 100}
        for c, t in rows
    ]
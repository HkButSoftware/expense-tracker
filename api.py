from contextlib import asynccontextmanager

from fastapi import FastAPI

import database


# the lifespan determines what happens at the start and then 
# at the end, here it's just yielding which is pausing
# with the current state saved
@asynccontextmanager
async def lifespan(app):
    database.create_table()
    yield

# creating an app object, first lifespan is a kwarg
app = FastAPI(lifespan=lifespan)

# what happens if a get request is sent to the /expenses url
@app.get("/expenses")
def list_expenses():
    rows = database.get_expenses()
    return [
        {"id": i, "date": d, "category": c, "amount": a / 100}
        for i, d, c, a in rows
    ]
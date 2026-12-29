import pytest
from fastapi.testclient import TestClient

import api 
import database 


# When a test has a parameter called client, pytest runs the client fixture up to yield. 
# The yielded value becomes that parameter. The fixture stays paused while the test runs.
# When the test finishes, even if it fails, pytest resumes the fixture after yield. 
# after it closes the client. monkeypatch then restores DB_PATH. 
@pytest.fixture
def client(tmp_path, monkeypatch):
    # changes DB_PATH from database to tmp_path / test.db until test is over
    monkeypatch.setattr(database, "DB_PATH", tmp_path / "test.db")
    # test client sends request to my app without starting a server, with makes lifespan run
    with TestClient(api.app) as test_client:
        # yield hands the client to the test, then tidies up afterwards
        # with return, the client would be closed before the test could use it
        yield test_client


def test_add_then_list(client):
    new = {"amount": 19.99, "category": "food", "date": "2026-12-28"}
    assert client.post("/expenses", json=new).status_code == 201
    assert client.get("/expenses").json()[0]["category"] == "Food"


def test_add_negative_amount(client):
    new = {"amount": -19.99, "category": "food", "date": "2026-12-28"}
    assert client.post("/expenses", json=new).status_code == 422
    assert client.get("/expenses").json() == []


def test_delete_missing_id(client):
    new = {"amount": 19.99, "category": "food", "date": "2026-12-28"}
    client.post("/expenses", json=new)
    assert client.delete("/expenses/2").status_code == 404
    assert client.get("/expenses").json()[0]["category"] == "Food"


def test_get_totals(client):
    new = [{"amount": 20.00, "category": "food", "date": "2026-12-28"}, 
           {"amount": 250.00, "category": "food", "date": "2026-11-13"}]
    for expense in new:
        response = client.post("/expenses", json=expense)
        assert response.status_code == 201
    assert client.get("/totals").json()[0]["total"] == 270.00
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
        # if return was used the return would run immediately before any tests
        yield test_client


def test_add_then_list(client):
    new = {"amount": 19.99, "category": "food", "date": "2026-12-28"}
    assert client.post("/expenses", json=new).status_code == 201
    assert client.get("/expenses").json()[0]["category"] == "Food"
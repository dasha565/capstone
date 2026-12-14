from fastapi.testclient import TestClient

import main


def test_health():
    client = TestClient(main.app)

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_messages(monkeypatch):
    stored = []

    class FakeConnection:
        def __enter__(self):
            return self

        def __exit__(self, exc_type, exc_value, traceback):
            return False

        def execute(self, query, params=None):
            if query.startswith("INSERT INTO messages"):
                stored.append(params)
            elif query.startswith("SELECT author, text"):
                return self
            else:
                raise AssertionError(f"Unexpected SQL: {query}")

        def fetchall(self):
            return list(reversed(stored))

    monkeypatch.setattr(main, "connect", lambda: FakeConnection())
    client = TestClient(main.app)

    added = client.post(
        "/messages",
        json={"author": "Test", "text": "Hello"},
    )
    listed = client.get("/messages")

    assert added.status_code == 200
    assert added.json() == {"ok": True}
    assert listed.status_code == 200
    assert listed.json() == [{"author": "Test", "text": "Hello"}]


def test_invalid_message():
    client = TestClient(main.app)

    response = client.post("/messages", json={"author": "Test"})

    assert response.status_code == 422

def test_startup_adds_compatible_column(monkeypatch):
    executed_queries = []

    class FakeConnection:
        def __enter__(self):
            return self

        def __exit__(self, exc_type, exc_value, traceback):
            return False

        def execute(self, query):
            executed_queries.append(query)

    monkeypatch.setattr(main, "connect", lambda: FakeConnection())


    with TestClient(main.app) as client:
        assert client.get("/health").status_code == 200

    assert any(
        "CREATE TABLE IF NOT EXISTS messages" in query
        for query in executed_queries
    )
    assert any(
        "ADD COLUMN IF NOT EXISTS created_at" in query
        and "DEFAULT now()" in query
        for query in executed_queries
    )
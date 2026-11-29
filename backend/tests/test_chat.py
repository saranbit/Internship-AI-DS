from fastapi.testclient import TestClient
from backend.app.main import app

client = TestClient(app)


def test_chat_multiturn_context():
    session_id = "test-session-multiturn"

    # Turn 1: State interest in Data Scientist
    r1 = client.post("/api/chat", json={
        "session_id": session_id,
        "message": "I want to become a Data Scientist."
    })
    assert r1.status_code == 200
    data1 = r1.json()
    assert data1["career"] == "Data Scientist"

    # Turn 2: Follow-up specifying current skills without repeating the career name
    r2 = client.post("/api/chat", json={
        "session_id": session_id,
        "message": "I know Python basics. What should I learn next?"
    })
    assert r2.status_code == 200
    data2 = r2.json()
    # Counselor remembers Data Scientist from previous turn
    assert data2["career"] == "Data Scientist"
    assert "Python" in data2["message"]

    # Verify conversation history length in SQLite
    hist = client.get(f"/api/chat/history/{session_id}")
    assert hist.status_code == 200
    messages = hist.json()["messages"]
    assert len(messages) >= 4


def test_chat_comparison_and_salaries():
    # Career comparison
    res = client.post("/api/chat", json={
        "session_id": "test-compare",
        "message": "Compare AI Engineer and Data Scientist"
    })
    assert res.status_code == 200
    assert "AI Engineer" in res.json()["message"]
    assert "Data Scientist" in res.json()["message"]

    # Salary inquiry
    sal = client.post("/api/chat", json={
        "session_id": "test-salary",
        "message": "What is the salary of a Cloud Engineer?"
    })
    assert sal.status_code == 200
    assert "LPA" in sal.json()["message"] or "$" in sal.json()["message"]

from fastapi.testclient import TestClient

from app import app
from career_extractor import extract_career
from nlp_engine import detect_intent

client = TestClient(app)


def test_health_and_career_catalog():
    health = client.get("/health")
    assert health.status_code == 200
    assert health.json()["careers"] >= 20

    careers = client.get("/api/careers")
    assert careers.status_code == 200
    assert len(careers.json()["careers"]) >= 20


def test_aliases_and_intents():
    assert extract_career("I want to become a web developer") == "Full Stack Developer"
    assert detect_intent("What salary does a data scientist earn?") == "salary"


def test_context_chat_and_history():
    session_id = "pytest-context"
    first = client.post("/api/chat", json={"session_id": session_id, "message": "Tell me about AI Engineer"})
    assert first.status_code == 200

    follow_up = client.post("/api/chat", json={"session_id": session_id, "message": "What skills should I learn?"})
    assert follow_up.status_code == 200
    assert follow_up.json()["career"] == "AI Engineer"

    history = client.get(f"/api/sessions/{session_id}/history")
    assert history.status_code == 200
    assert len(history.json()["messages"]) >= 4


def test_recommendation_skill_gap_and_resume():
    recommendations = client.post("/api/recommendations", json={
        "skills": ["Python", "SQL"],
        "interests": ["data"],
        "education": "Computer Science",
    })
    assert recommendations.status_code == 200
    assert recommendations.json()["recommendations"]

    gap = client.post("/api/skill-gap", json={"career": "AI Engineer", "skills": ["Python"]})
    assert gap.status_code == 200
    assert "Python" not in gap.json()["missing_skills"]

    resume = client.post("/api/resume", json={
        "career": "AI Engineer",
        "education": "B.Tech",
        "experience": "two AI projects",
        "skills": ["Python"],
    })
    assert resume.status_code == 200
    assert resume.json()["career"] == "AI Engineer"


def test_preferences_and_roadmap_progress():
    session_id = "pytest-progress"
    preferences = client.put(f"/api/sessions/{session_id}/preferences", json={
        "interests": ["technology"],
        "current_skills": ["Python"],
        "education": "B.Tech",
        "preferred_career": "AI Engineer",
        "settings": {"voice": False},
    })
    assert preferences.status_code == 200

    update = client.put(f"/api/sessions/{session_id}/roadmap/AI Engineer", json={
        "completed_steps": ["Learn fundamentals"],
    })
    assert update.status_code == 200

    progress = client.get(f"/api/sessions/{session_id}/roadmap/AI Engineer")
    assert progress.status_code == 200
    assert progress.json()["completed_steps"] == ["Learn fundamentals"]

    settings = client.put(f"/api/settings/{session_id}", json={"voice": False, "theme": "light"})
    assert settings.status_code == 200
    assert settings.json()["theme"] == "light"

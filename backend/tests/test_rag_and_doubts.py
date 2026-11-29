import pytest
from fastapi.testclient import TestClient
from backend.app.main import app
from backend.app.services.rag_engine import (
    search_subject_knowledge,
    search_study_resources,
    generate_rag_answer,
    get_all_study_resources,
)
from backend.app.services.response_engine import generate_response

client = TestClient(app)


def test_subject_knowledge_retrieval():
    # Backpropagation
    doc = search_subject_knowledge("What is backpropagation in neural networks?")
    assert doc is not None
    assert doc["id"] == "backpropagation"
    assert "chain rule" in doc["explanation"].lower()

    # Docker vs VM
    doc_docker = search_subject_knowledge("Explain Docker vs Virtual Machines")
    assert doc_docker is not None
    assert doc_docker["id"] == "docker-vs-vm"
    assert "hypervisor" in doc_docker["explanation"].lower()

    # SQL Indexing
    doc_sql = search_subject_knowledge("What is SQL database indexing?")
    assert doc_sql is not None
    assert doc_sql["id"] == "sql-indexing"
    assert "b-tree" in doc_sql["explanation"].lower()

    # Non-CS switch
    doc_switch = search_subject_knowledge("How do I switch from mechanical engineering to software?")
    assert doc_switch is not None
    assert doc_switch["id"] == "non-cs-switch"


def test_study_resources_retrieval():
    all_res = get_all_study_resources()
    assert len(all_res) >= 15

    # Search for deep learning
    dl_res = search_study_resources("Deep Learning", limit=3)
    assert len(dl_res) > 0
    assert any("deep learning" in r["title"].lower() or "deeplearning" in r["provider"].lower() for r in dl_res)

    # Search for web development
    web_res = search_study_resources("Full Stack React JavaScript", limit=3)
    assert len(web_res) > 0
    assert any("freecodecamp" in r["provider"].lower() or "odin" in r["provider"].lower() or "helsinki" in r["provider"].lower() for r in web_res)


def test_rag_generation():
    rag_out = generate_rag_answer("Where can I learn Machine Learning online for free?")
    assert rag_out is not None
    assert rag_out["intent"] == "study_resources"
    assert "http" in rag_out["message"]
    assert "Coursera" in rag_out["message"] or "DeepLearning" in rag_out["message"] or "Fast.ai" in rag_out["message"]


def test_chat_response_handles_doubts_and_courses():
    # 1. Subject doubt: Backpropagation
    res1 = generate_response("Explain backpropagation in AI", session_id="test-rag-session")
    assert res1["intent"] == "concept_explanation"
    assert "backpropagation" in res1["message"].lower()
    assert "http" in res1["message"]

    # 2. Study resources request
    res2 = generate_response("Where can I study Full Stack Web Development online?", session_id="test-rag-session")
    assert res2["intent"] == "study_resources"
    assert "http" in res2["message"]

    # 3. Career doubt: Math for AI
    res3 = generate_response("Is advanced math required for AI?", session_id="test-rag-session")
    assert res3["intent"] == "concept_explanation"
    assert "math" in res3["message"].lower()


def test_api_endpoints_courses_and_palettes():
    # Courses list
    resp_courses = client.get("/api/courses")
    assert resp_courses.status_code == 200
    courses_data = resp_courses.json()
    assert "courses" in courses_data
    assert len(courses_data["courses"]) >= 15

    # Courses search
    resp_search = client.get("/api/courses/search?q=Python")
    assert resp_search.status_code == 200
    search_data = resp_search.json()
    assert len(search_data["courses"]) > 0

    # Palettes
    resp_palettes = client.get("/api/palettes")
    assert resp_palettes.status_code == 200
    palettes_data = resp_palettes.json()
    assert "palettes" in palettes_data
    palette_ids = [p["id"] for p in palettes_data["palettes"]]
    assert "cyber" in palette_ids
    assert "azure" in palette_ids
    assert "emerald" in palette_ids
    assert "sunset" in palette_ids
    assert "obsidian" in palette_ids

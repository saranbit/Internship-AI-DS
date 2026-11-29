import pytest
from fastapi.testclient import TestClient
from backend.app.main import app
from backend.app.services.career_service import get_career, search_careers, reload_careers
from backend.app.services.career_extractor import extract_career
from backend.app.services.response_engine import generate_response
from backend.app.services.document_parser import parse_resume_document
from backend.app.services.gemini_service import is_gemini_available

client = TestClient(app)

@pytest.fixture(autouse=True)
def setup_careers():
    reload_careers()

def test_universal_career_retrieval():
    # Medical
    derma = get_career("Dermatologist")
    assert derma is not None
    assert derma["category"] == "Medical & Healthcare"

    # Aviation
    pilot = get_career("Commercial Pilot")
    assert pilot is not None
    assert pilot["category"] == "Aviation & Defense"

    # Commerce & Finance
    ca = get_career("Chartered Accountant (CA)")
    assert ca is not None
    assert ca["category"] == "Commerce, Finance & Management"

    # Engineering
    mech = get_career("Mechanical Engineer")
    assert mech is not None
    assert mech["category"] == "Engineering"

    # Law
    lawyer = get_career("Corporate Lawyer")
    assert lawyer is not None
    assert lawyer["category"] == "Law, Public Policy & Government"

def test_dermatologist_without_neet_scenario():
    res = generate_response("How to become a dermatologist without NEET?")
    assert "Dermatologist" in (res.get("career") or "")
    assert res.get("intent") == "education_pathway"
    msg = res.get("message", "")
    # Must correctly explain the legal requirement and alternative pathways
    assert "NEET" in msg
    assert "MBBS" in msg
    assert "Aesthetician" in msg or "Cosmetology" in msg

def test_commerce_to_software_engineer_scenario():
    res = generate_response("Can a commerce student become a software engineer?")
    assert res.get("intent") == "career_transition"
    msg = res.get("message", "")
    assert "Yes" in msg
    assert "Python" in msg or "JavaScript" in msg or "BCA" in msg

def test_pilot_after_12th_scenario():
    res = generate_response("How can I become a commercial pilot after 12th?")
    assert "Commercial Pilot" in (res.get("career") or "")
    msg = res.get("message", "")
    assert "DGCA" in msg or "CPL" in msg
    assert "Physics" in msg

def test_document_parser_txt():
    content = b"John Doe - Senior Software Engineer with Python and AWS experience."
    success, text = parse_resume_document("resume.txt", content)
    assert success is True
    assert "Python" in text
    assert "AWS" in text

def test_auth_system_flow():
    # 1. Guest creation
    guest_res = client.post("/api/auth/guest")
    assert guest_res.status_code == 200
    guest_data = guest_res.json()
    assert guest_data["status"] == "ok"
    assert guest_data["user"]["is_guest"] is True
    guest_id = guest_data["user"]["id"]

    # 2. Register account
    import secrets
    unique_email = f"student_{secrets.token_hex(4)}@careervoice.ai"
    reg_res = client.post("/api/auth/register", json={
        "name": "Alex Student",
        "email": unique_email,
        "password": "strongPassword123"
    })
    assert reg_res.status_code == 200
    reg_data = reg_res.json()
    assert reg_data["user"]["email"] == unique_email
    user_id = reg_data["user"]["id"]

    # 3. Login account
    log_res = client.post("/api/auth/login", json={
        "email": unique_email,
        "password": "strongPassword123"
    })
    assert log_res.status_code == 200
    assert log_res.json()["user"]["id"] == user_id

    # 4. Profile me
    me_res = client.get(f"/api/auth/me?user_id={user_id}")
    assert me_res.status_code == 200
    assert me_res.json()["user"]["name"] == "Alex Student"

    # 5. Link session
    link_res = client.post("/api/auth/link-session", json={
        "user_id": user_id,
        "session_id": "test-session-42"
    })
    assert link_res.status_code == 200

def test_resume_upload_endpoint():
    dummy_resume = b"Alex Developer. Skills: Python, SQL, React, Git, REST APIs. Built scalable cloud services."
    files = {"file": ("resume.txt", dummy_resume, "text/plain")}
    data = {"career": "Software Engineer"}
    res = client.post("/api/resume/upload", files=files, data=data)
    assert res.status_code == 200
    payload = res.json()
    assert "analysis" in payload
    assert payload["analysis"]["ats_score"] >= 40
    assert "Python" in payload["analysis"]["matched_skills"]

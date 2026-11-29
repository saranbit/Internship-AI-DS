from backend.app.services.career_service import (
    get_all_careers, get_career, search_careers, get_career_categories,
    roadmap_for, get_interview_questions_for,
)


def test_career_knowledge_base_size():
    careers = get_all_careers()
    assert len(careers) >= 20, "Knowledge base must contain at least 20 careers"


def test_career_fields_completeness():
    ai_eng = get_career("AI Engineer")
    assert ai_eng is not None
    assert ai_eng["name"] == "AI Engineer"
    assert "description" in ai_eng
    assert "responsibilities" in ai_eng and len(ai_eng["responsibilities"]) >= 3
    assert "skills" in ai_eng and len(ai_eng["skills"]) >= 3
    assert "technical_skills" in ai_eng
    assert "beginner" in ai_eng["technical_skills"]
    assert "intermediate" in ai_eng["technical_skills"]
    assert "advanced" in ai_eng["technical_skills"]
    assert "soft_skills" in ai_eng
    assert "tools" in ai_eng
    assert "projects" in ai_eng
    assert "roadmap" in ai_eng
    assert "salary" in ai_eng
    assert "disclaimer" in ai_eng["salary"]
    assert "market_outlook" in ai_eng
    assert "faqs" in ai_eng


def test_career_search_and_filters():
    # Keyword search
    dev_results = search_careers(query="developer")
    assert len(dev_results) >= 2

    # Category search
    ai_results = search_careers(category="Artificial Intelligence & Data")
    assert len(ai_results) >= 3

    # Unknown query
    empty_results = search_careers(query="astronomer999xyz")
    assert len(empty_results) == 0


def test_roadmap_retrieval():
    roadmap = roadmap_for("Data Scientist")
    assert roadmap is not None
    assert len(roadmap) >= 4


def test_interview_questions_retrieval():
    questions = get_interview_questions_for("AI Engineer")
    assert len(questions) >= 3
    assert any("RAG" in q["question"] or "LoRA" in q["question"] or "Technical" in q.get("category", "") for q in questions)

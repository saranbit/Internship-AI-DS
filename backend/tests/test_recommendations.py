from backend.app.services.recommendation_engine import compute_recommendations
from backend.app.services.skill_gap_engine import analyze_skill_gap
from backend.app.services.resume_engine import analyze_resume
from backend.app.services.interview_engine import evaluate_answer


def test_recommendation_scoring():
    res = compute_recommendations(
        skills=["Python", "Pandas", "Machine Learning"],
        interests=["Data", "Analytics", "Research"],
        education="Computer Science",
        work_style="analytical",
        experience_level="Intermediate"
    )
    recs = res["recommendations"]
    assert len(recs) == 3
    top_careers = [r["career"] for r in recs]
    assert "Data Scientist" in top_careers or "Machine Learning Engineer" in top_careers or "AI Engineer" in top_careers
    assert recs[0]["score"] >= 60
    assert len(recs[0]["why_it_fits"]) >= 1


def test_skill_gap_analysis():
    gap = analyze_skill_gap("AI Engineer", ["Python", "HTML", "Java"])
    assert gap is not None
    assert gap["career"] == "AI Engineer"
    assert "Python" in [s.lower() for s in gap["possessed_skills"]] or any("python" in s.lower() for s in gap["possessed_skills"])
    assert len(gap["missing_skills"]) >= 2
    assert len(gap["priority_order"]) >= 2
    assert len(gap["suggested_learning_plan"]) >= 1


def test_resume_analysis():
    analysis = analyze_resume(
        career_name="Software Engineer",
        resume_text="Experienced developer proficient in Python, SQL, Git, and REST APIs. Built applications for 2 years.",
        education="B.Tech Computer Science",
        skills=["Python", "SQL", "Git"]
    )
    assert analysis is not None
    assert analysis["career"] == "Software Engineer"
    assert analysis["ats_score"] > 50
    assert len(analysis["tailored_bullet_points"]) >= 2
    assert len(analysis["resume_summary_suggestions"]) >= 1


def test_interview_feedback():
    feedback = evaluate_answer(
        career_name="Frontend Developer",
        question="How does React Virtual DOM work?",
        user_answer=(
            "React maintains a lightweight in-memory representation of the DOM. "
            "When state updates, it generates a new Virtual DOM tree and diffs it against the previous one "
            "using the reconciliation algorithm, batching minimal updates to the real browser DOM."
        )
    )
    assert feedback["score"] >= 70
    assert len(feedback["strengths"]) >= 1
    assert "sample_answer" in feedback

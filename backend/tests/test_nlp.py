from backend.app.services.nlp_engine import detect_intent, extract_skills_from_text, normalize_text
from backend.app.services.career_extractor import extract_career, extract_all_careers


def test_intent_detection_variations():
    # Salary intent variations
    assert detect_intent("What is the salary of an AI Engineer?") == "salary"
    assert detect_intent("How much can I earn as a Data Scientist?") == "salary"
    assert detect_intent("What is the expected package for full stack?") == "salary"
    assert detect_intent("What is the pay for DevOps?") == "salary"

    # Skills intent variations
    assert detect_intent("What skills do I need for Data Science?") == "skills"
    assert detect_intent("What should I learn in 2026?") == "skills"
    assert detect_intent("What technologies are required?") == "skills"

    # Career path / Roadmap variations
    assert detect_intent("How do I become a Software Engineer?") == "career_path"
    assert detect_intent("Create a roadmap to become a Full Stack Developer") == "career_path"
    assert detect_intent("Steps to become a Cloud Engineer") == "career_path"

    # Greetings and help
    assert detect_intent("Hello!") == "greeting"
    assert detect_intent("Good morning counselor") == "greeting"
    assert detect_intent("Help me understand what you can do") == "help"
    assert detect_intent("Goodbye and thank you") == "goodbye"

    # Comparison
    assert detect_intent("Compare AI Engineer and Data Scientist") == "career_comparison"
    assert detect_intent("Frontend vs Backend Developer") == "career_comparison"

    # Recommendations
    assert detect_intent("Which technology career is right for me?") == "career_recommendation"
    assert detect_intent("Can you recommend a career?") == "career_recommendation"

    # Resume & Interview
    assert detect_intent("Help me improve my resume") == "resume_guidance"
    assert detect_intent("How do I prepare for technical interviews?") == "interview_preparation"
    assert detect_intent("How do I prepare for my first internship?") == "internship_guidance"


def test_career_extraction_accuracy():
    assert extract_career("Tell me about an AI Engineer") == "AI Engineer"
    assert extract_career("How to become a Data Scientist") == "Data Scientist"
    assert extract_career("What skills do I need for DevOps?") == "DevOps Engineer"
    assert extract_career("Cybersecurity career outlook") == "Cybersecurity Analyst"
    assert extract_career("I want to learn Machine Learning") == "Machine Learning Engineer"
    assert extract_career("Becoming a Product Manager") == "Product Manager"
    assert extract_career("Android developer roadmap") == "Android Developer"
    assert extract_career("UI/UX Designer salary") == "UI/UX Designer"

    # Comparison: extract both
    both = extract_all_careers("Compare AI Engineer and Data Scientist")
    assert "AI Engineer" in both
    assert "Data Scientist" in both


def test_skill_extraction_from_text():
    skills = extract_skills_from_text("I know Python, SQL, and Docker, and I like React")
    assert "Python" in skills
    assert "Sql" in skills or "SQL" in [s.upper() for s in skills]
    assert "Docker" in skills
    assert "React" in skills

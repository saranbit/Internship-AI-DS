from backend.app.services.career_service import CAREERS

careers = {
    name: {
        "description": career["description"],
        "skills": career["skills"],
        "salary": career["salary"],
        "education": career["education"],
    }
    for name, career in CAREERS.items()
}

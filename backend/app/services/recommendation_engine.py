from typing import List, Dict, Any
from backend.app.services.career_service import CAREERS, get_all_careers


def compute_recommendations(
    skills: List[str],
    interests: List[str],
    education: str = "",
    favorite_subjects: List[str] = None,
    work_style: str = "",
    career_goals: str = "",
    experience_level: str = "Beginner"
) -> Dict[str, Any]:
    """
    Transparent rule-based multi-criteria career recommendation engine.
    Computes grounded compatibility scores based on skill overlap, interest affinity,
    subject alignment, and target career goals.
    """
    favorite_subjects = favorite_subjects or []
    normalized_user_skills = {s.strip().lower() for s in skills if s.strip()}
    normalized_interests = {i.strip().lower() for i in interests if i.strip()}
    normalized_subjects = {s.strip().lower() for s in favorite_subjects if s.strip()}

    scored_careers = []

    for career in get_all_careers():
        score = 0
        reasons = []

        # 1. Skill Overlap (Max 40 points)
        career_skills = {s.lower() for s in career.get("skills", [])}
        career_beginner_skills = {s.lower() for s in career.get("technical_skills", {}).get("beginner", [])}
        all_c_skills = career_skills.union(career_beginner_skills)

        matching_skills = [
            s.title() for s in normalized_user_skills if any(s in cs or cs in s for cs in all_c_skills)
        ]

        if matching_skills:
            skill_pts = min(40, len(matching_skills) * 12)
            score += skill_pts
            reasons.append(f"Your background in {', '.join(matching_skills[:3])} directly applies to this role.")

        # 2. Interest Alignment (Max 30 points)
        career_interests = {i.lower() for i in career.get("interests", [])}
        # Also check category as an interest
        career_category = career.get("category", "").lower()

        matching_interests = []
        for ui in normalized_interests:
            if ui in career_interests or ui in career_category or any(ui in ci for ci in career_interests):
                matching_interests.append(ui)

        if matching_interests:
            interest_pts = min(30, len(matching_interests) * 15)
            score += interest_pts
            reasons.append(f"Your passion for {', '.join(matching_interests[:2])} aligns with day-to-day responsibilities.")

        # 3. Subject Alignment (Max 15 points)
        for subj in normalized_subjects:
            if subj in career.get("description", "").lower() or any(subj in s.lower() for s in career.get("skills", [])):
                score += 8
                reasons.append(f"Your interest in {subj.title()} provides strong academic groundwork.")

        # 4. Work style & category affinity (Max 15 points)
        if work_style:
            ws_lower = work_style.lower()
            if "creative" in ws_lower and career.get("category") == "Product & Design":
                score += 15
                reasons.append("Your creative, human-centered work preference is ideal for product design.")
            elif "analytical" in ws_lower and "Data" in career.get("category", ""):
                score += 15
                reasons.append("Your analytical problem-solving preference fits data and machine learning.")
            elif "builder" in ws_lower and "Development" in career.get("category", ""):
                score += 15
                reasons.append("Your builder mindset matches hands-on software development.")
            elif "security" in ws_lower and "Cybersecurity" in career.get("category", ""):
                score += 15
                reasons.append("Your vigilance and systems investigation mindset fits cybersecurity.")

        # Baseline minimum score to ensure useful results
        if not reasons:
            score = 35
            reasons.append("A high-demand technology field that offers structured learning pathways for beginners.")

        # Cap score between 35 and 98%
        final_score = min(98, max(35, score))

        # Determine missing essential skills
        all_required = career.get("skills", [])
        missing = [s for s in all_required if s.lower() not in normalized_user_skills][:4]

        # Determine beginner project recommendation
        b_projects = career.get("projects", {}).get("beginner", [])
        suggested_project = b_projects[0] if b_projects else {
            "title": f"Foundation {career['name']} Project",
            "description": f"Build a practical starter application using {all_required[0] if all_required else 'core tools'}."
        }

        # Starting point advice
        starting_point = (
            f"Start with {all_required[0] if all_required else 'fundamentals'} and complete a hands-on project to build early momentum."
        )

        scored_careers.append({
            "career": career["name"],
            "score": final_score,
            "category": career.get("category", "General"),
            "description": career["description"],
            "salary": career.get("salary", {}).get("range_inr", "Competitive"),
            "why_it_fits": reasons,
            "matching_skills": matching_skills,
            "skills_to_develop": missing,
            "recommended_starting_point": starting_point,
            "suggested_project": suggested_project
        })

    # Sort descending by score
    scored_careers.sort(key=lambda x: x["score"], reverse=True)
    top_3 = scored_careers[:3]

    return {
        "recommendations": top_3,
        "user_summary": {
            "evaluated_skills": skills,
            "evaluated_interests": interests,
            "education": education,
            "experience_level": experience_level
        }
    }

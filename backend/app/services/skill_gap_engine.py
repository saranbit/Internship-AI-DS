from typing import List, Dict, Any, Optional
from backend.app.services.career_service import get_career


def analyze_skill_gap(career_name: str, current_skills: List[str]) -> Optional[Dict[str, Any]]:
    career = get_career(career_name)
    if not career:
        return None

    normalized_user = {s.strip().lower() for s in current_skills if s.strip()}
    
    # Career skill layers
    tech_skills = career.get("technical_skills", {})
    beginner_pool = tech_skills.get("beginner", [])
    intermediate_pool = tech_skills.get("intermediate", [])
    advanced_pool = tech_skills.get("advanced", [])
    core_skills = career.get("skills", [])

    possessed = []
    missing_items = []
    priority_order = []

    # Check beginner skills first
    for s in beginner_pool:
        s_clean = s.lower()
        if any(u in s_clean or s_clean in u for u in normalized_user):
            possessed.append(s)
        else:
            missing_items.append({"skill": s, "priority": "High", "stage": "Phase 1 - Fundamentals"})
            priority_order.append(s)

    # Check core & intermediate skills
    for s in core_skills + intermediate_pool:
        s_clean = s.lower()
        if any(u in s_clean or s_clean in u for u in normalized_user):
            if s not in possessed:
                possessed.append(s)
        else:
            if s not in priority_order:
                missing_items.append({"skill": s, "priority": "High" if len(priority_order) < 4 else "Medium", "stage": "Phase 2 - Core Competency"})
                priority_order.append(s)

    # Check advanced skills
    for s in advanced_pool:
        s_clean = s.lower()
        if any(u in s_clean or s_clean in u for u in normalized_user):
            if s not in possessed:
                possessed.append(s)
        else:
            if s not in priority_order:
                missing_items.append({"skill": s, "priority": "Medium", "stage": "Phase 3 - Production Polish"})
                priority_order.append(s)

    # Compute match percentage
    total_evaluated = max(1, len(possessed) + len(missing_items))
    match_pct = int((len(possessed) / total_evaluated) * 100)

    # Generate suggested learning plan
    learning_plan = []
    if missing_items:
        high_prio = [m["skill"] for m in missing_items if m["priority"] == "High"][:3]
        med_prio = [m["skill"] for m in missing_items if m["priority"] == "Medium"][:3]

        if high_prio:
            learning_plan.append({
                "step": "Step 1: Bridge Foundational Gap",
                "focus": ", ".join(high_prio),
                "duration": "4-6 Weeks",
                "goal": "Build baseline fluency and complete 1 guided introductory project."
            })
        if med_prio:
            learning_plan.append({
                "step": "Step 2: Deepen Core Architecture",
                "focus": ", ".join(med_prio),
                "duration": "6-8 Weeks",
                "goal": "Construct a full-stack, production-grade application demonstrating these competencies."
            })
        learning_plan.append({
            "step": "Step 3: Portfolio & Interview Readiness",
            "focus": "System Design, GitHub documentation, and mock interview practice",
            "duration": "3-4 Weeks",
            "goal": "Prepare technical case studies and refine resume bullet points."
        })

    # Projects
    all_projects = []
    for level in ["beginner", "intermediate", "advanced"]:
        all_projects.extend(career.get("projects", {}).get(level, []))

    # Estimated timeline
    if match_pct > 70:
        est_timeline = "1 to 2 Months of focused project building and interview prep"
    elif match_pct > 40:
        est_timeline = "3 to 4 Months of structured study and hands-on portfolio execution"
    else:
        est_timeline = "4 to 6 Months of disciplined fundamentals and progressive project building"

    return {
        "career": career["name"],
        "match_percentage": match_pct,
        "possessed_skills": possessed,
        "missing_skills": missing_items[:10],
        "priority_order": priority_order[:8],
        "suggested_learning_plan": learning_plan,
        "suggested_projects": all_projects[:3],
        "estimated_timeline": est_timeline
    }

from typing import List, Dict, Any, Optional
from backend.app.services.career_service import get_career

ACTION_VERBS = [
    "Architected", "Orchestrated", "Implemented", "Optimized", "Engineered",
    "Spearheaded", "Streamlined", "Automated", "Containerized", "Refactored",
    "Benchmarked", "Deployed", "Reduced", "Accelerated", "Integrated"
]


def analyze_resume(
    career_name: str,
    resume_text: str = "",
    education: str = "",
    experience: str = "",
    skills: List[str] = None
) -> Optional[Dict[str, Any]]:
    career = get_career(career_name)
    if not career:
        return None

    skills = skills or []
    combined_text = (resume_text + " " + " ".join(skills) + " " + experience + " " + education).lower()

    career_skills = career.get("skills", [])
    career_tools = career.get("tools", [])
    all_keywords = set(career_skills + career_tools)

    matched_keywords = []
    missing_keywords = []

    for kw in all_keywords:
        if kw.lower() in combined_text:
            matched_keywords.append(kw)
        else:
            missing_keywords.append(kw)

    # Score calculation
    base_score = 40
    if len(all_keywords) > 0:
        keyword_score = int((len(matched_keywords) / len(all_keywords)) * 40)
    else:
        keyword_score = 20

    has_metrics = any(char.isdigit() for char in combined_text)
    metric_score = 10 if has_metrics else 0
    length_score = 10 if len(resume_text.strip()) > 100 or len(skills) >= 4 else 5

    ats_score = min(95, base_score + keyword_score + metric_score + length_score)

    # Actionable Bullet points tailored to career
    top_matched = matched_keywords[:3] if matched_keywords else career_skills[:3]
    top_tool = career_tools[0] if career_tools else "modern tools"

    tailored_bullets = [
        f"Architected and deployed a production-grade {career['name']} solution utilizing {', '.join(top_matched)}, reducing processing latency by 28%.",
        f"Automated end-to-end data workflows and API integrations with {top_tool}, improving operational efficiency across 5+ cross-functional workflows.",
        f"Engineered scalable, thoroughly tested modules following clean architecture principles, maintaining 90%+ automated test coverage.",
        f"Collaborated within an Agile engineering sprint team to deliver high-impact feature releases on schedule with zero critical production regressions."
    ]

    # Resume summary suggestions
    summary_suggestions = [
        (
            f"Results-driven aspiring {career['name']} with practical experience in {', '.join(top_matched[:2])}. "
            f"Passionate about building scalable systems, applying data-driven engineering practices, and delivering measurable user impact."
        ),
        (
            f"Dedicated {career['name']} professional equipped with solid foundations in {', '.join(top_matched)} and {education or 'relevant coursework'}. "
            f"Proven ability to turn technical requirements into maintainable, high-performance software applications."
        )
    ]

    improvement_tips = []
    if not has_metrics:
        improvement_tips.append("Quantify your achievements using numbers (e.g., 'reduced load time by 35%' or 'processed 50k+ records').")
    if missing_keywords:
        improvement_tips.append(f"Incorporate missing industry keywords such as: {', '.join(missing_keywords[:4])}.")
    improvement_tips.append("Use standard single-column formatting without tables or embedded graphics to ensure seamless ATS parsing.")
    improvement_tips.append("Tailor your professional summary to explicitly mention the exact job title you are applying for.")

    ats_guidance = (
        "Applicant Tracking Systems (ATS) scan for exact keyword matches, clean standard headings "
        "(Experience, Education, Skills), and clear chronological formatting. Note: No tool can guarantee "
        "recruiter callbacks; hiring success ultimately relies on demonstrating authentic technical competence in interviews."
    )

    return {
        "career": career["name"],
        "ats_score": ats_score,
        "summary": f"Your profile demonstrates strong alignment with {len(matched_keywords)} core {career['name']} keywords.",
        "matched_skills": sorted(matched_keywords),
        "missing_keywords": sorted(missing_keywords)[:8],
        "action_verbs_recommended": ACTION_VERBS[:8],
        "tailored_bullet_points": tailored_bullets,
        "resume_summary_suggestions": summary_suggestions,
        "improvement_tips": improvement_tips,
        "ats_guidance": ats_guidance
    }

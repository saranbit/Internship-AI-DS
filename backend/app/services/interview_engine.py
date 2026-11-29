from typing import List, Dict, Any, Optional
from backend.app.services.career_service import get_career, get_interview_questions_for


def get_questions(career_name: str) -> List[Dict[str, Any]]:
    return get_interview_questions_for(career_name)


def evaluate_answer(career_name: str, question: str, user_answer: str) -> Dict[str, Any]:
    career = get_career(career_name)
    ans = user_answer.strip()
    words = ans.split()
    word_count = len(words)

    # Find the corresponding sample question if available
    questions = get_questions(career_name)
    matched_q = None
    for q in questions:
        if q["question"].lower() in question.lower() or question.lower() in q["question"].lower():
            matched_q = q
            break

    sample_answer = matched_q.get("sample_answer", "State your methodology, explain technical trade-offs, and cite a concrete project example.") if matched_q else "State your methodology, explain technical trade-offs, and cite a concrete project example."
    tips = matched_q.get("tips", "Be concise, structured, and use industry-standard terminology.") if matched_q else "Be concise, structured, and use industry-standard terminology."

    # Scoring criteria:
    # 1. Length & Depth (max 30 pts): 40-150 words is optimal
    # 2. Structure & Clues (max 30 pts): mentions trade-offs, steps, example
    # 3. Domain Keywords (max 40 pts): matching career technical keywords
    score = 10
    strengths = []
    improvements = []

    if word_count < 15:
        score += 15
        improvements.append("Your response is quite brief. Elaborate on your technical approach, specific tools, and the rationale behind your decisions.")
    elif 15 <= word_count < 40:
        score += 25
        strengths.append("Clear and direct response.")
        improvements.append("Add a concrete project example or explain how you handle edge cases to show deeper mastery.")
    elif 40 <= word_count <= 250:
        score += 35
        strengths.append("Excellent detail and thorough explanation.")
    else:
        score += 25
        improvements.append("Consider condensing your response so you communicate the core insight within 1-2 minutes.")

    # Check structural markers
    structure_words = [
        "first", "because", "trade-off", "example", "result", "benefit", "tested",
        "optimized", "implemented", "situation", "using", "when", "algorithm",
        "process", "approach", "ensures", "reconciliation", "architecture"
    ]
    matched_structures = [w for w in structure_words if w in ans.lower()]
    if len(matched_structures) >= 2:
        score += 30
        strengths.append(f"Effective communication structure highlighting technical mechanisms ({', '.join(matched_structures[:2])}).")
    elif len(matched_structures) == 1:
        score += 20
        strengths.append(f"Good technical explanation using '{matched_structures[0]}'.")
    else:
        score += 15
        improvements.append("Use the STAR (Situation, Task, Action, Result) framework or clearly state step-by-step reasoning.")

    # Check career technical keywords
    if career:
        skills = [s.lower() for s in career.get("skills", [])]
        matched_skills = [s.title() for s in skills if s in ans.lower()]
        if matched_skills:
            score += min(35, len(matched_skills) * 15)
            strengths.append(f"Great use of domain-relevant terminology: {', '.join(matched_skills)}.")
        else:
            score += 15
            improvements.append(f"Incorporate specific technical terms relevant to {career['name']} (e.g., architecture, tooling, or frameworks).")
    else:
        score += 20

    final_score = min(98, max(30, score))

    if final_score >= 80:
        critique = "Strong, polished interview response! You demonstrated technical competence and structured articulation."
    elif final_score >= 60:
        critique = "Good baseline answer. Bolstering your response with a real project example and explicit metrics will make it memorable to interviewers."
    else:
        critique = "Promising start, but needs more substance. Review the sample answer and tips below to see how experienced engineers structure this explanation."

    return {
        "score": final_score,
        "strengths": strengths,
        "areas_for_improvement": improvements,
        "critique": critique,
        "sample_answer": sample_answer,
        "tips": tips
    }

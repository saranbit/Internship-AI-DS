"""
Conversation Service: Coordinates chat memory, recommendation generation,
skill gap analysis, resume feedback, and interview coaching.
"""
from typing import List, Dict, Any, Optional
from backend.app.services.response_engine import generate_response
from backend.app.services.recommendation_engine import compute_recommendations
from backend.app.services.skill_gap_engine import analyze_skill_gap
from backend.app.services.resume_engine import analyze_resume
from backend.app.services.interview_engine import get_questions, evaluate_answer
from backend.app.database.db import (
    get_conversation_history,
    clear_conversation_history,
    get_user_preferences,
    save_user_preferences,
    get_roadmap_progress_db,
    save_roadmap_progress_db,
)


def generate_chat_response(message: str, session_id: str = "default") -> Dict[str, Any]:
    res = generate_response(message, session_id)
    # Ensure backwards compatibility for older tests expecting "response" key as well
    res["response"] = res["message"]
    return res


def get_history(session_id: str, limit: int = 50) -> List[Dict[str, Any]]:
    return get_conversation_history(session_id, limit)


def clear_history(session_id: str):
    clear_conversation_history(session_id)


def recommendations(
    skills: List[str],
    interests: List[str],
    education: str = "",
    favorite_subjects: Optional[List[str]] = None,
    work_style: str = "",
    career_goals: str = "",
    experience_level: str = "Beginner"
) -> List[Dict[str, Any]]:
    result = compute_recommendations(
        skills=skills,
        interests=interests,
        education=education,
        favorite_subjects=favorite_subjects,
        work_style=work_style,
        career_goals=career_goals,
        experience_level=experience_level
    )
    return result["recommendations"]


def recommendations_full(
    skills: List[str],
    interests: List[str],
    education: str = "",
    favorite_subjects: Optional[List[str]] = None,
    work_style: str = "",
    career_goals: str = "",
    experience_level: str = "Beginner"
) -> Dict[str, Any]:
    return compute_recommendations(
        skills=skills,
        interests=interests,
        education=education,
        favorite_subjects=favorite_subjects,
        work_style=work_style,
        career_goals=career_goals,
        experience_level=experience_level
    )


def skill_gap(career: str, skills: List[str]) -> Optional[Dict[str, Any]]:
    return analyze_skill_gap(career, skills)


def resume_analysis(
    career: str,
    resume_text: str = "",
    education: str = "",
    experience: str = "",
    skills: Optional[List[str]] = None
) -> Optional[Dict[str, Any]]:
    return analyze_resume(career, resume_text, education, experience, skills)


def resume_bullets(
    career: str,
    education: str = "",
    experience: str = "",
    skills: Optional[List[str]] = None
) -> Optional[Dict[str, Any]]:
    return analyze_resume(career, "", education, experience, skills)


def interview_questions(career_name: str) -> Optional[Dict[str, Any]]:
    q_list = get_questions(career_name)
    if not q_list:
        return None
    return {"career": career_name, "questions": q_list}


def interview_feedback(career_name: str, question: str, user_answer: str) -> Dict[str, Any]:
    return evaluate_answer(career_name, question, user_answer)


def get_preferences(session_id: str) -> Dict[str, Any]:
    return get_user_preferences(session_id)


def set_preferences(session_id: str, request_data: Any):
    if hasattr(request_data, "dict"):
        d = request_data.dict()
    elif isinstance(request_data, dict):
        d = request_data
    else:
        d = {}

    save_user_preferences(
        session_id=session_id,
        interests=d.get("interests", []),
        current_skills=d.get("current_skills", []),
        education=d.get("education", ""),
        preferred_career=d.get("preferred_career", ""),
        settings=d.get("settings", {})
    )


def get_roadmap_progress(session_id: str, career_name: str) -> Dict[str, Any]:
    return get_roadmap_progress_db(session_id, career_name)


def set_roadmap_progress(session_id: str, career_name: str, completed_steps: List[str]) -> Dict[str, Any]:
    save_roadmap_progress_db(session_id, career_name, completed_steps)
    return get_roadmap_progress_db(session_id, career_name)

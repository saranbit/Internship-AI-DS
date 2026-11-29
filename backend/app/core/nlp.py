"""
Re-export NLP engine functions for backward compatibility.
"""
from backend.app.services.nlp_engine import detect_intent, normalize_text, extract_skills_from_text
from backend.app.services.career_extractor import extract_career, extract_all_careers

__all__ = [
    "detect_intent",
    "normalize_text",
    "extract_skills_from_text",
    "extract_career",
    "extract_all_careers",
]

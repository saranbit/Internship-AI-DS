"""
Gemini AI Integration Service for CareerVoice AI
Uses Google Gemini 3.5 Flash Lite REST API with automatic offline RAG fallback.
"""

import os
import re
import json
import logging
from typing import Optional, Dict, Any, List
import urllib.request
import urllib.error
from dotenv import load_dotenv

load_dotenv()

logger = logging.getLogger(__name__)

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")

SYSTEM_INSTRUCTION = """You are CareerVoice AI, an intelligent, empathetic, and authoritative career counseling and educational guidance AI.
Tagline: "Speak Your Ambition. Discover Your Future."

Your Mission:
1. Provide deep, accurate, structured, and realistic career guidance for students (school & college), job seekers, working professionals, and career switchers.
2. Cover all professional sectors: Technology, Engineering, Medicine & Healthcare, Aviation, Defense, Commerce, Finance, Law, Science, Arts & Skilled Trades.
3. Strict Regulatory Truth: Never hallucinate medical, legal, or aviation qualifications. For example, practicing as a licensed medical Dermatologist in India strictly requires qualifying NEET-UG for MBBS and NEET-PG for MD Dermatology. Clearly contrast regulated medical pathways from alternative cosmetic/aesthetic routes without NEET.
4. Structure your response with clear Markdown formatting:
   - Clean headings (###, ####)
   - Bullet points and tables where useful
   - Realistic salary expectations in both INR (LPA) and USD ($)
   - Step-by-step progressive milestones (beginner to advanced)
   - Concrete next steps and resources
5. Be inspiring, direct, concise, and helpful. Avoid fluff or generic marketing clichés.
"""


def is_gemini_available() -> bool:
    return bool(GEMINI_API_KEY and len(GEMINI_API_KEY) > 10)


def generate_gemini_response(
    message: str,
    career_context: Optional[Dict[str, Any]] = None,
    history: Optional[List[Dict[str, str]]] = None,
    timeout_sec: int = 8
) -> Optional[Dict[str, Any]]:
    """
    Calls Google Gemini API via lightweight HTTP REST.
    Returns Dict with message and speech_text, or None if unavailable/fails.
    """
    if not is_gemini_available():
        return None

    url = f"https://generativelanguage.googleapis.com/v1beta/models/{GEMINI_MODEL}:generateContent?key={GEMINI_API_KEY}"

    context_prompt = ""
    if career_context:
        c_name = career_context.get("name", "")
        c_cat = career_context.get("category", "")
        c_skills = ", ".join(career_context.get("skills", [])[:5])
        c_salary = career_context.get("salary", {}).get("range_inr", "")
        context_prompt = f"\n[Grounded Database Context for {c_name} ({c_cat}): Skills: {c_skills}. Salary Benchmark: {c_salary}]\n"

    # Assemble conversation prompt
    full_prompt = f"{SYSTEM_INSTRUCTION}\n{context_prompt}\nUser Question: {message}\nProvide your comprehensive, student-friendly career counseling answer:"

    payload = {
        "contents": [
            {
                "parts": [
                    {"text": full_prompt}
                ]
            }
        ],
        "generationConfig": {
            "temperature": 0.4,
            "maxOutputTokens": 1000
        }
    }

    try:
        data = json.dumps(payload).encode("utf-8")
        req = urllib.request.Request(
            url,
            data=data,
            headers={"Content-Type": "application/json"},
            method="POST"
        )
        with urllib.request.urlopen(req, timeout=timeout_sec) as response:
            if response.status == 200:
                resp_json = json.loads(response.read().decode("utf-8"))
                candidates = resp_json.get("candidates", [])
                if candidates:
                    parts = candidates[0].get("content", {}).get("parts", [])
                    if parts:
                        text = parts[0].get("text", "").strip()
                        if text:
                            # Generate clean speech summary
                            speech = re.sub(r"[#*`_\-\[\]\(\)]", " ", text)
                            speech = re.sub(r"\s+", " ", speech).strip()
                            speech = speech[:280] + "..." if len(speech) > 280 else speech

                            return {
                                "message": text,
                                "speech_text": speech,
                                "model": GEMINI_MODEL,
                                "source": "gemini"
                            }
    except Exception as e:
        logger.warning(f"Gemini API call failed: {e}. Falling back to offline engine.")
        return None

    return None

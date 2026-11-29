from fastapi import APIRouter, HTTPException, Query, UploadFile, File, Body, Form
from typing import Optional, List, Dict, Any

from backend.app.schemas.models import (
    ChatRequest, ChatResponse, PreferenceRequest, RecommendationRequest,
    SkillGapRequest, ResumeAnalyzeRequest, RoadmapProgressRequest,
    InterviewFeedbackRequest,
)
from backend.app.services.career_service import (
    CAREERS, get_all_careers, get_career, search_careers, get_career_categories,
    roadmap_for, get_interview_questions_for,
)
from backend.app.services.conversation_service import (
    generate_chat_response, get_history, clear_history,
    recommendations, recommendations_full, skill_gap,
    resume_analysis, interview_questions, interview_feedback,
    set_preferences, get_preferences,
    set_roadmap_progress, get_roadmap_progress,
)
from backend.app.services.voice_service import (
    transcribe_audio_file, synthesize_speech_base64
)
from backend.app.services.document_parser import parse_resume_document
from backend.app.services.gemini_service import generate_gemini_response
from backend.app.database.db import (
    create_user, authenticate_user, get_user_by_id, create_guest_user,
    link_session_to_user, get_user_sessions,
)

router = APIRouter()


# ---------------------------------------------------------------------------
# Health & Service Metadata
# ---------------------------------------------------------------------------
@router.get("/health")
@router.get("/api/health")
def health():
    return {
        "status": "ok",
        "service": "CareerVoice AI",
        "tagline": "Speak Your Ambition. Discover Your Future.",
        "careers": len(CAREERS),
        "careers_count": len(CAREERS),
        "version": "1.0.0"
    }


# ---------------------------------------------------------------------------
# Career Explorer Endpoints
# ---------------------------------------------------------------------------
@router.get("/api/careers")
def list_careers():
    return {"careers": get_all_careers()}


@router.get("/api/careers/categories")
def list_categories():
    return {"categories": get_career_categories()}


@router.get("/api/careers/search")
def search_career_list(
    q: str = Query(default="", description="Search query string"),
    category: str = Query(default="", description="Category filter")
):
    results = search_careers(query=q, category=category)
    return {"query": q, "category": category, "count": len(results), "careers": results}


@router.get("/api/careers/{career_identifier}")
def career_detail(career_identifier: str):
    career = get_career(career_identifier)
    if not career:
        raise HTTPException(status_code=404, detail=f"Career '{career_identifier}' not found in knowledge base")
    return career


# ---------------------------------------------------------------------------
# Learning Roadmaps
# ---------------------------------------------------------------------------
@router.get("/api/roadmaps/{career_name}")
@router.get("/api/roadmap/{career_name}")
def get_roadmap(career_name: str, level: str = Query(default="all")):
    career = get_career(career_name)
    if not career:
        raise HTTPException(status_code=404, detail=f"Career '{career_name}' not found")
    data = roadmap_for(career_name, level=level)
    return {"career": career["name"], "category": career.get("category"), "level": level, "roadmap": data}


@router.get("/api/sessions/{session_id}/roadmap/{career_name}")
def get_user_roadmap_progress(session_id: str, career_name: str):
    career = get_career(career_name)
    if not career:
        raise HTTPException(status_code=404, detail=f"Career '{career_name}' not found")
    return get_roadmap_progress(session_id, career["name"])


@router.put("/api/sessions/{session_id}/roadmap/{career_name}")
def update_user_roadmap_progress(session_id: str, career_name: str, req: RoadmapProgressRequest):
    career = get_career(career_name)
    if not career:
        raise HTTPException(status_code=404, detail=f"Career '{career_name}' not found")
    return set_roadmap_progress(session_id, career["name"], req.completed_steps)


# ---------------------------------------------------------------------------
# Conversational AI Counselor
# ---------------------------------------------------------------------------
@router.post("/api/chat", response_model=ChatResponse)
def chat_endpoint(request: ChatRequest):
    return generate_chat_response(request.message, request.session_id)


@router.get("/api/chat/history/{session_id}")
@router.get("/api/sessions/{session_id}/history")
def get_chat_history(session_id: str, limit: int = Query(default=50, ge=1, le=500)):
    messages = get_history(session_id, limit)
    return {"session_id": session_id, "messages": messages}


@router.delete("/api/chat/history/{session_id}")
@router.delete("/api/sessions/{session_id}/history")
def delete_chat_history(session_id: str):
    clear_history(session_id)
    return {"status": "success", "message": f"Cleared conversation history for session '{session_id}'"}


# ---------------------------------------------------------------------------
# Voice Processing Services (STT & TTS)
# ---------------------------------------------------------------------------
@router.post("/api/voice/transcribe")
async def voice_transcribe(audio_file: UploadFile = File(...)):
    """Transcribes an uploaded audio file (wav/mp3/webm) using SpeechRecognition."""
    content = await audio_file.read()
    fmt = "wav"
    if audio_file.filename:
        ext = audio_file.filename.split(".")[-1].lower()
        if ext in ("wav", "webm", "mp3", "ogg"):
            fmt = ext

    result = transcribe_audio_file(content, file_format=fmt)
    if not result.get("success"):
        return {"success": False, "text": "", "error": result.get("error")}
    return {"success": True, "text": result.get("text"), "error": None}


@router.post("/api/voice/synthesize")
def voice_synthesize(payload: Dict[str, Any] = Body(...)):
    """Synthesizes text to base64 audio stream for browser or backend playback."""
    text = payload.get("text", "")
    rate = payload.get("rate", 175)
    engine = payload.get("engine", "pyttsx3")

    if not text:
        raise HTTPException(status_code=400, detail="Text field cannot be empty")

    result = synthesize_speech_base64(text, engine_choice=engine, rate=rate)
    return result


# ---------------------------------------------------------------------------
# Recommendation & Analysis Modules
# ---------------------------------------------------------------------------
@router.post("/api/recommendations")
def get_career_recommendations(request: RecommendationRequest):
    result = recommendations_full(
        skills=request.skills,
        interests=request.interests,
        education=request.education,
        favorite_subjects=request.favorite_subjects,
        work_style=request.work_style,
        career_goals=request.career_goals,
        experience_level=request.experience_level
    )
    return result


@router.post("/api/skill-gap")
def get_skill_gap(request: SkillGapRequest):
    result = skill_gap(request.career, request.skills)
    if not result:
        raise HTTPException(status_code=404, detail=f"Target career '{request.career}' not found")
    return result


@router.post("/api/resume/analyze")
@router.post("/api/resume")
def analyze_user_resume(request: ResumeAnalyzeRequest):
    result = resume_analysis(
        career=request.career,
        resume_text=request.resume_text,
        education=request.education,
        experience=request.experience,
        skills=request.skills
    )
    if not result:
        raise HTTPException(status_code=404, detail=f"Target career '{request.career}' not found")
    return result


@router.post("/api/resume/upload")
async def upload_resume_file(
    file: UploadFile = File(...),
    career: str = Form("Software Engineer"),
    job_description: Optional[str] = Form(None)
):
    contents = await file.read()
    if not contents:
        raise HTTPException(status_code=400, detail="Uploaded file is empty")

    success, text = parse_resume_document(file.filename or "resume.txt", contents)
    if not success or not text.strip():
        raise HTTPException(status_code=422, detail="Could not extract readable text from uploaded file. Please upload a valid PDF, DOCX, or TXT file.")

    analysis = resume_analysis(
        career=career,
        resume_text=text
    )
    if not analysis:
        raise HTTPException(status_code=404, detail=f"Target career '{career}' not found")

    # Optional Gemini AI ATS Evaluation
    ai_evaluation = None
    ai_prompt = (
        f"Perform an ATS Resume Review for the role of {career}.\n"
        f"Resume Excerpt:\n{text[:1500]}\n\n"
        "Provide:\n"
        "1. Overall Recruiter Impression (2 sentences)\n"
        "2. Top 3 Strengths\n"
        "3. Top 3 Critical Missing Elements / Red Flags\n"
        "4. Exact ATS Action Verbs to add"
    )
    c_obj = get_career(career)
    gem_res = generate_gemini_response(ai_prompt, career_context=c_obj, timeout_sec=6)
    if gem_res:
        ai_evaluation = gem_res["message"]

    return {
        "filename": file.filename,
        "extracted_length": len(text),
        "text_preview": text[:300] + "..." if len(text) > 300 else text,
        "analysis": analysis,
        "ai_evaluation": ai_evaluation
    }


# ---------------------------------------------------------------------------
# Interview Lab
# ---------------------------------------------------------------------------
@router.get("/api/interview/questions/{career_name}")
@router.get("/api/interview/{career_name}")
def get_interview_questions(career_name: str):
    career = get_career(career_name)
    if not career:
        raise HTTPException(status_code=404, detail=f"Career '{career_name}' not found")
    questions = get_interview_questions_for(career["name"])
    return {"career": career["name"], "questions": questions}


@router.post("/api/interview/feedback")
def submit_interview_answer(request: InterviewFeedbackRequest):
    career = get_career(request.career)
    if not career:
        raise HTTPException(status_code=404, detail=f"Career '{request.career}' not found")
    return interview_feedback(career["name"], request.question, request.user_answer)


# ---------------------------------------------------------------------------
# User Preferences & Settings
# ---------------------------------------------------------------------------
@router.get("/api/sessions/{session_id}/preferences")
def read_preferences(session_id: str):
    return get_preferences(session_id)


@router.put("/api/sessions/{session_id}/preferences")
def update_user_preferences_endpoint(session_id: str, request: PreferenceRequest):
    set_preferences(session_id, request)
    return get_preferences(session_id)


@router.get("/api/settings/{session_id}")
def read_settings(session_id: str):
    prefs = get_preferences(session_id)
    return prefs.get("settings", {})


@router.put("/api/settings/{session_id}")
@router.post("/api/settings/{session_id}")
def update_settings(session_id: str, settings: Dict[str, Any] = Body(...)):
    prefs = get_preferences(session_id)
    prefs["settings"] = settings
    set_preferences(session_id, PreferenceRequest(**prefs))
    return settings


# ---------------------------------------------------------------------------
# Online Study Resources & Courses (RAG)
# ---------------------------------------------------------------------------
@router.get("/api/courses")
def list_courses(category: Optional[str] = None):
    from backend.app.services.rag_engine import get_all_study_resources
    return {"courses": get_all_study_resources(category)}


@router.get("/api/courses/search")
def search_courses_endpoint(q: str = Query(default="", description="Search topic")):
    from backend.app.services.rag_engine import search_study_resources
    return {"courses": search_study_resources(q, limit=10)}


# ---------------------------------------------------------------------------
# UI Color Palettes
# ---------------------------------------------------------------------------
@router.get("/api/palettes")
def get_color_palettes():
    return {
        "palettes": [
            {
                "id": "cyber",
                "name": "Cyber Neon",
                "tagline": "Electric Violet & High-Energy Cyan",
                "primary": "#72A7FF",
                "accent": "#75E0D2",
                "secondary": "#9B8CFF",
                "bg": "#080B12",
                "surface": "#111722",
                "surface_elevated": "#171F2D",
            },
            {
                "id": "azure",
                "name": "Apple Midnight",
                "tagline": "Deep Cobalt & Crisp Ice Blue",
                "primary": "#38BDF8",
                "accent": "#818CF8",
                "secondary": "#60A5FA",
                "bg": "#070B16",
                "surface": "#0E1626",
                "surface_elevated": "#152035",
            },
            {
                "id": "emerald",
                "name": "Matrix Emerald",
                "tagline": "Luminous Mint & Bio-Tech Jade",
                "primary": "#10B981",
                "accent": "#34D399",
                "secondary": "#6EE7B7",
                "bg": "#04100D",
                "surface": "#0A1F1A",
                "surface_elevated": "#102B24",
            },
            {
                "id": "sunset",
                "name": "Solar Flare",
                "tagline": "Warm Amber & Vivid Coral Rose",
                "primary": "#F59E0B",
                "accent": "#F43F5E",
                "secondary": "#FB923C",
                "bg": "#120906",
                "surface": "#1F120D",
                "surface_elevated": "#2B1A13",
            },
            {
                "id": "obsidian",
                "name": "Titanium Luxury",
                "tagline": "Monochrome Minimalist Slate",
                "primary": "#E2E8F0",
                "accent": "#94A3B8",
                "secondary": "#CBD5E1",
                "bg": "#09090B",
                "surface": "#141417",
                "surface_elevated": "#1E1E24",
            }
        ]
    }


# ---------------------------------------------------------------------------
# Multi-User Authentication & Isolation Endpoints
# ---------------------------------------------------------------------------
from pydantic import BaseModel, EmailStr


class RegisterRequest(BaseModel):
    name: str
    email: str
    password: str


class LoginRequest(BaseModel):
    email: str
    password: str


class LinkSessionRequest(BaseModel):
    user_id: str
    session_id: str


@router.post("/api/auth/register")
def register_account(req: RegisterRequest):
    if not req.email or not req.password:
        raise HTTPException(status_code=400, detail="Email and password are required")
    if len(req.password) < 6:
        raise HTTPException(status_code=400, detail="Password must be at least 6 characters")
    try:
        user = create_user(name=req.name.strip() or "Student Explorer", email=req.email, password=req.password)
        return {"status": "ok", "user": user, "token": user["id"]}
    except Exception as e:
        raise HTTPException(status_code=400, detail="An account with this email already exists")


@router.post("/api/auth/login")
def login_account(req: LoginRequest):
    user = authenticate_user(req.email, req.password)
    if not user:
        raise HTTPException(status_code=401, detail="Invalid email or password")
    return {"status": "ok", "user": user, "token": user["id"]}


@router.post("/api/auth/guest")
def continue_as_guest():
    guest = create_guest_user()
    return {"status": "ok", "user": guest, "token": guest["id"]}


@router.get("/api/auth/me")
def get_current_user_profile(user_id: str = Query(...)):
    user = get_user_by_id(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return {"user": user}


@router.post("/api/auth/link-session")
def link_session(req: LinkSessionRequest):
    link_session_to_user(req.session_id, req.user_id)
    return {"status": "ok"}


@router.get("/api/auth/sessions/{user_id}")
def list_user_sessions(user_id: str):
    sessions = get_user_sessions(user_id)
    return {"user_id": user_id, "sessions": sessions}

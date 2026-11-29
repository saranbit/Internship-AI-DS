from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=4000)
    session_id: str = Field(default="default", min_length=1, max_length=100)
    voice_enabled: bool = False


class ChatResponse(BaseModel):
    session_id: str
    message: str
    speech_text: str
    intent: str
    career: Optional[str] = None
    related_careers: List[str] = Field(default_factory=list)
    timestamp: str


class ProjectItem(BaseModel):
    title: str
    description: str


class ProjectsByLevel(BaseModel):
    beginner: List[ProjectItem] = Field(default_factory=list)
    intermediate: List[ProjectItem] = Field(default_factory=list)
    advanced: List[ProjectItem] = Field(default_factory=list)


class TechnicalSkillsByLevel(BaseModel):
    beginner: List[str] = Field(default_factory=list)
    intermediate: List[str] = Field(default_factory=list)
    advanced: List[str] = Field(default_factory=list)


class RoadmapPhase(BaseModel):
    phase: str
    level: str
    title: str
    description: str
    duration: str


class FAQItem(BaseModel):
    question: str
    answer: str


class SalaryDetails(BaseModel):
    range_inr: str
    range_usd: str
    experience_breakdown: Dict[str, str] = Field(default_factory=dict)
    disclaimer: str


class CareerDetail(BaseModel):
    id: str
    name: str
    category: str
    aliases: List[str] = Field(default_factory=list)
    description: str
    responsibilities: List[str] = Field(default_factory=list)
    skills: List[str] = Field(default_factory=list)
    technical_skills: TechnicalSkillsByLevel
    soft_skills: List[str] = Field(default_factory=list)
    tools: List[str] = Field(default_factory=list)
    education: str
    certifications: List[str] = Field(default_factory=list)
    projects: ProjectsByLevel
    roadmap: List[RoadmapPhase] = Field(default_factory=list)
    job_titles: List[str] = Field(default_factory=list)
    career_progression: List[str] = Field(default_factory=list)
    salary: SalaryDetails
    market_outlook: str
    related_careers: List[str] = Field(default_factory=list)
    faqs: List[FAQItem] = Field(default_factory=list)


class RecommendationRequest(BaseModel):
    skills: List[str] = Field(default_factory=list)
    interests: List[str] = Field(default_factory=list)
    education: str = ""
    favorite_subjects: List[str] = Field(default_factory=list)
    work_style: str = ""
    career_goals: str = ""
    experience_level: str = "Beginner"


class RecommendedCareer(BaseModel):
    career: str
    score: int
    category: str
    description: str
    salary: str
    why_it_fits: List[str] = Field(default_factory=list)
    matching_skills: List[str] = Field(default_factory=list)
    skills_to_develop: List[str] = Field(default_factory=list)
    recommended_starting_point: str
    suggested_project: Dict[str, str] = Field(default_factory=dict)


class RecommendationResponse(BaseModel):
    recommendations: List[RecommendedCareer]
    user_summary: Dict[str, Any] = Field(default_factory=dict)


class SkillGapRequest(BaseModel):
    career: str
    skills: List[str] = Field(default_factory=list)


class MissingSkillItem(BaseModel):
    skill: str
    priority: str
    stage: str


class SkillGapResponse(BaseModel):
    career: str
    match_percentage: int
    possessed_skills: List[str] = Field(default_factory=list)
    missing_skills: List[MissingSkillItem] = Field(default_factory=list)
    priority_order: List[str] = Field(default_factory=list)
    suggested_learning_plan: List[Dict[str, Any]] = Field(default_factory=list)
    suggested_projects: List[Dict[str, str]] = Field(default_factory=list)
    estimated_timeline: str


class ResumeAnalyzeRequest(BaseModel):
    career: str
    resume_text: str = ""
    education: str = ""
    experience: str = ""
    skills: List[str] = Field(default_factory=list)


class ResumeAnalyzeResponse(BaseModel):
    career: str
    ats_score: int
    summary: str
    matched_skills: List[str] = Field(default_factory=list)
    missing_keywords: List[str] = Field(default_factory=list)
    action_verbs_recommended: List[str] = Field(default_factory=list)
    tailored_bullet_points: List[str] = Field(default_factory=list)
    resume_summary_suggestions: List[str] = Field(default_factory=list)
    improvement_tips: List[str] = Field(default_factory=list)
    ats_guidance: str


class InterviewQuestionItem(BaseModel):
    id: str
    category: str
    question: str
    sample_answer: str
    tips: str


class InterviewQuestionsResponse(BaseModel):
    career: str
    questions: List[InterviewQuestionItem]


class InterviewFeedbackRequest(BaseModel):
    career: str
    question: str
    user_answer: str = Field(min_length=2)


class InterviewFeedbackResponse(BaseModel):
    score: int
    strengths: List[str] = Field(default_factory=list)
    areas_for_improvement: List[str] = Field(default_factory=list)
    critique: str
    sample_answer: str
    tips: str


class PreferenceRequest(BaseModel):
    interests: List[str] = Field(default_factory=list)
    current_skills: List[str] = Field(default_factory=list)
    education: str = ""
    preferred_career: str = ""
    settings: Dict[str, Any] = Field(default_factory=dict)


class RoadmapProgressRequest(BaseModel):
    completed_steps: List[str] = Field(default_factory=list)


class MessageModel(BaseModel):
    id: Optional[int] = None
    role: str
    content: str
    speech_text: Optional[str] = None
    intent: Optional[str] = None
    career: Optional[str] = None
    created_at: Optional[str] = None

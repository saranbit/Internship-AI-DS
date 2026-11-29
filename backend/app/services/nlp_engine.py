import re
from typing import Dict, List, Optional, Tuple, Set

# Comprehensive intent definitions with patterns and regex phrases
INTENT_PATTERNS: Dict[str, List[str]] = {
    "greeting": [
        r"\b(hello|hi|hey|greetings|good morning|good afternoon|good evening|howdy|sup)\b",
    ],
    "goodbye": [
        r"\b(bye|goodbye|see you|take care|farewell|exit|quit|bye bye)\b",
    ],
    "help": [
        r"\b(help|how does this work|what can you do|how to use|commands|features|guide me)\b",
    ],
    "career_comparison": [
        r"\b(compare|versus| vs |difference between|which is better|how does .* differ from)\b",
    ],
    "career_recommendation": [
        r"\b(recommend|suggest|what career|which career|which.*career|what.*career|career for me|career.*right for me|career path for me|best career|help me choose|suitable career|what should i choose)\b",
    ],
    "list_careers": [
        r"\b(list careers|show careers|all careers|available careers|what careers|career options|what jobs|browse careers)\b",
    ],
    "skill_gap_analysis": [
        r"\b(skill gap|gap analysis|missing skills|what am i missing|what skills am i missing|compare my skills|skills needed from my current)\b",
    ],
    "internship_guidance": [
        r"\b(internship|first internship|fresher|campus placement|entry level job|how to get hired|intern advice)\b",
    ],
    "resume_guidance": [
        r"\b(resume|cv|curriculum vitae|ats|bullet points|project description for resume|improve my resume|resume summary)\b",
    ],
    "interview_preparation": [
        r"\b(interviews?|mock interviews?|interview prep|technical questions?|hr questions?|practice interviews?|interview lab)\b",
    ],
    "career_path": [
        r"\b(roadmap|career path|how to become|how do i become|how can i become|steps to become|learning path|stages to|how to start as a|journey to)\b",
    ],
    "salary": [
        r"\b(salary|pay|earning|income|ctc|package|compensation|how much can i earn|average pay|payout|expected salary)\b",
    ],
    "skills": [
        r"\b(skill|skills|what should i learn|technologies|tech stack|tools needed|required skills|what do i need to learn|what to study)\b",
    ],
    "education": [
        r"\b(education|degree|qualification|college|university|b\.?tech|bca|mca|certifications|educational requirement)\b",
    ],
    "career_growth": [
        r"\b(growth|future outlook|demand|scope|market outlook|career progression|promotions|future of|is .* in demand)\b",
    ],
    "study_resources": [
        r"\b(where to (learn|study)|where can i (study|learn)|courses?|free courses?|study online|online courses?|study websites?|best websites?|platforms? to (learn|study)|learning resources?|websites? to (study|learn))\b",
    ],
    "concept_explanation": [
        r"\b(what is (backpropagation|docker|kubernetes|vdom|react fiber|microservices|rag|fine[- ]?tuning|gradient descent|indexing|acid)|explain|how does .* work|difference between .* and .*|how do .* work)\b",
    ],
    "career_doubt": [
        r"\b(non[- ]?cs|switch (to|from|into|careers?)|without (a )?degree|is math (needed|required)|transition to|career change|mechanical|civil to|from other background)\b",
    ],
    "career_info": [
        r"\b(tell me about|what is|information about|overview|describe|what does a .* do|responsibilities of|explain)\b",
    ]
}

# Known skill vocabulary for entity extraction from conversation text
COMMON_SKILLS_VOCAB: Set[str] = {
    "python", "java", "javascript", "typescript", "c++", "c#", "go", "golang", "rust", "php", "ruby", "kotlin", "swift", "dart",
    "html", "css", "react", "next.js", "vue", "angular", "tailwind", "node.js", "express", "fastapi", "django", "flask", "spring boot",
    "sql", "postgresql", "mysql", "mongodb", "redis", "sqlite", "oracle", "snowflake",
    "docker", "kubernetes", "aws", "azure", "gcp", "terraform", "linux", "bash", "git", "ci/cd", "github actions", "ansible",
    "machine learning", "deep learning", "nlp", "computer vision", "pytorch", "tensorflow", "scikit-learn", "pandas", "numpy", "statistics", "data analysis",
    "figma", "ui/ux", "wireframing", "agile", "scrum", "jira", "product management", "tableau", "power bi", "excel", "selenium", "playwright"
}


def normalize_text(text: str) -> str:
    """Normalize text by lowering, stripping, and reducing whitespace."""
    if not text:
        return ""
    cleaned = text.lower().strip()
    return re.sub(r"\s+", " ", cleaned)


def detect_intent(text: str) -> str:
    """
    Detects user intent using priority ordering and regex matching.
    """
    normalized = normalize_text(text)
    if not normalized:
        return "unknown"

    # Evaluation priority order
    priority_order = [
        "goodbye",
        "greeting",
        "career_comparison",
        "study_resources",
        "concept_explanation",
        "career_doubt",
        "skill_gap_analysis",
        "resume_guidance",
        "interview_preparation",
        "internship_guidance",
        "career_path",
        "salary",
        "skills",
        "education",
        "career_growth",
        "career_recommendation",
        "list_careers",
        "career_info",
        "help",
    ]

    for intent in priority_order:
        patterns = INTENT_PATTERNS.get(intent, [])
        for pattern in patterns:
            if re.search(pattern, normalized):
                return intent

    return "unknown"


def extract_skills_from_text(text: str) -> List[str]:
    """
    Extracts skill mentions from user input (e.g., 'I know Python, SQL, and Docker').
    """
    if not text:
        return []

    tokens = " " + normalize_text(text) + " "
    found_skills = set()

    for skill in COMMON_SKILLS_VOCAB:
        pattern = r"\b" + re.escape(skill) + r"\b"
        if re.search(pattern, tokens):
            found_skills.add(skill.title())

    return sorted(list(found_skills))

import os
import json
import re
from typing import Dict, Any, List, Optional, Tuple
from backend.app.services.nlp_engine import normalize_text

DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")
SUBJECT_KNOWLEDGE_PATH = os.path.join(DATA_DIR, "subject_knowledge.json")
STUDY_RESOURCES_PATH = os.path.join(DATA_DIR, "study_resources.json")
CAREERS_PATH = os.path.join(DATA_DIR, "careers.json")

# In-memory caches
_SUBJECT_DOCS: List[Dict[str, Any]] = []
_STUDY_RESOURCES: List[Dict[str, Any]] = []
_CAREERS: List[Dict[str, Any]] = []


def _load_data():
    global _SUBJECT_DOCS, _STUDY_RESOURCES, _CAREERS
    if not _SUBJECT_DOCS and os.path.exists(SUBJECT_KNOWLEDGE_PATH):
        try:
            with open(SUBJECT_KNOWLEDGE_PATH, "r", encoding="utf-8") as f:
                _SUBJECT_DOCS = json.load(f)
        except Exception as e:
            print(f"Error loading subject knowledge: {e}")

    if not _STUDY_RESOURCES and os.path.exists(STUDY_RESOURCES_PATH):
        try:
            with open(STUDY_RESOURCES_PATH, "r", encoding="utf-8") as f:
                _STUDY_RESOURCES = json.load(f)
        except Exception as e:
            print(f"Error loading study resources: {e}")

    if not _CAREERS and os.path.exists(CAREERS_PATH):
        try:
            with open(CAREERS_PATH, "r", encoding="utf-8") as f:
                _CAREERS = json.load(f)
        except Exception as e:
            print(f"Error loading careers: {e}")


_load_data()


def get_all_study_resources(category: Optional[str] = None) -> List[Dict[str, Any]]:
    """Return all study resources, optionally filtered by category."""
    _load_data()
    if not category:
        return _STUDY_RESOURCES
    cat_lower = category.lower()
    return [r for r in _STUDY_RESOURCES if cat_lower in r.get("category", "").lower()]


def search_study_resources(query: str, limit: int = 5) -> List[Dict[str, Any]]:
    """Search study courses and platforms by title, skills, category, and description."""
    _load_data()
    q_norm = normalize_text(query)
    q_tokens = set(q_norm.split())
    if not q_tokens:
        return _STUDY_RESOURCES[:limit]

    scored: List[Tuple[float, Dict[str, Any]]] = []
    for res in _STUDY_RESOURCES:
        score = 0.0
        title_lower = res.get("title", "").lower()
        desc_lower = res.get("description", "").lower()
        cat_lower = res.get("category", "").lower()
        skills = [s.lower() for s in res.get("skills", [])]

        # Exact phrase in title or provider
        if q_norm in title_lower:
            score += 15.0

        for tok in q_tokens:
            if len(tok) < 2:
                continue
            if tok in title_lower:
                score += 6.0
            if tok in cat_lower:
                score += 5.0
            if any(tok in s for s in skills):
                score += 5.0
            if tok in desc_lower:
                score += 2.0

        if score > 0:
            scored.append((score, res))

    scored.sort(key=lambda x: x[0], reverse=True)
    return [item[1] for item in scored[:limit]]


def search_subject_knowledge(query: str) -> Optional[Dict[str, Any]]:
    """Find best matching subject knowledge document."""
    _load_data()
    q_norm = normalize_text(query)
    if not q_norm:
        return None

    q_clean = re.sub(r"[^\w\s]", " ", q_norm)
    q_tokens = [w for w in q_clean.split() if len(w) > 1]
    if not q_tokens:
        return None

    best_doc = None
    best_score = 0.0

    for doc in _SUBJECT_DOCS:
        score = 0.0
        doc_id = doc.get("id", "").lower()
        title_lower = doc.get("title", "").lower()
        keywords = [k.lower() for k in doc.get("keywords", [])]

        # 1. Exact phrase match in query
        for kw in keywords:
            if kw in q_norm:
                score += 25.0
                break

        # 2. Check full keyword token presence (all tokens of kw present in query)
        for kw in keywords:
            kw_tokens = [w for w in re.sub(r"[^\w\s]", " ", kw).split() if len(w) > 1]
            if not kw_tokens:
                continue
            if all(any(kt == qt for qt in q_tokens) for kt in kw_tokens):
                score += 20.0

        # Exact doc id match
        if doc_id.replace("-", " ") in q_norm or doc_id.replace("-", "") in q_norm:
            score += 30.0

        if score > best_score:
            best_score = score
            best_doc = doc

    if best_score >= 15.0:
        return best_doc
    return None


def generate_rag_answer(query: str) -> Optional[Dict[str, Any]]:
    """
    RAG Answer Generator:
    Answers technical doubts, conceptual questions, course requests, and career transitions
    with structured guidance and direct online study references.
    """
    _load_data()
    q_norm = normalize_text(query)

    # 1. Check if user is asking for courses, platforms, or websites to study first
    study_intent_phrases = [
        "where to learn", "where can i study", "where can i learn", "free course", "free courses",
        "online course", "online courses", "study online", "study websites", "best websites",
        "platforms to learn", "platforms to study", "learning resources", "courses for"
    ]
    is_study_query = any(phrase in q_norm for phrase in study_intent_phrases) or (
        "courses" in q_norm and any(w in q_norm for w in ["online", "free", "where", "best", "study", "learn"])
    )

    if is_study_query:
        courses = search_study_resources(query, limit=4)
        if courses:
            lines = [
                "### 🎓 Top Online Study Websites & Courses\n\n"
                "Here are the highest-rated, verified online platforms and certified courses for your query:\n"
            ]
            for c in courses:
                lines.append(
                    f"### 📌 [{c['title']}]({c['url']})\n"
                    f"- **Platform / Provider:** `{c.get('provider')}`\n"
                    f"- **Cost:** `{c.get('cost')}` | **Level:** `{c.get('difficulty')}` | **Duration:** `{c.get('duration')}`\n"
                    f"- **Key Skills:** {', '.join(c.get('skills', [])[:5])}\n"
                    f"- **Overview:** {c.get('description')}\n"
                    f"- **Direct Link:** [Open {c['title']} Website ↗]({c['url']})\n"
                )

            lines.append(
                "#### 💡 Proven Study Advice:\n"
                "1. **Audit for Free:** Most university courses on Coursera and edX can be audited completely free without paying for certificates.\n"
                "2. **Hands-on Building:** Don't just watch videos—build at least one independent GitHub project for every course module you complete."
            )

            full_markdown = "\n".join(lines)
            speech_text = (
                f"I found {len(courses)} top online study resources, including {courses[0]['title']} on {courses[0].get('provider')}. "
                f"These courses range from free interactive tracks to certified programs."
            )

            return {
                "intent": "study_resources",
                "message": full_markdown,
                "speech_text": speech_text,
                "courses_count": len(courses)
            }

    # 2. Check for specific subject/conceptual knowledge match
    subj = search_subject_knowledge(query)
    if subj:
        md_lines = [subj.get("explanation", "")]
        websites = subj.get("study_websites", [])
        if websites:
            md_lines.append("\n#### 🌐 Recommended Online Study Websites & Courses:\n")
            for site in websites:
                md_lines.append(f"- **[{site['name']}]({site['url']})** ({site.get('type', 'Resource')})")

        matching_courses = search_study_resources(subj.get("title", "") + " " + subj.get("category", ""), limit=2)
        if matching_courses:
            md_lines.append("\n#### 🎓 Certified Online Learning Programs:\n")
            for c in matching_courses:
                md_lines.append(
                    f"- **[{c['title']}]({c['url']})** — *{c.get('provider')}*\n"
                    f"  `Cost:` {c.get('cost')} | `Difficulty:` {c.get('difficulty')} | `Duration:` {c.get('duration')}\n"
                    f"  *{c.get('description')}*"
                )

        if "action_plan" in subj:
            md_lines.append(f"\n#### 🚀 Actionable Next Steps:\n{subj['action_plan']}")

        full_markdown = "\n".join(md_lines)
        speech_text = (
            f"{subj.get('title')}. {subj.get('summary')} "
            f"You can study this online through {websites[0]['name'] if websites else 'recommended online resources'}."
        )

        return {
            "intent": "concept_explanation",
            "message": full_markdown,
            "speech_text": speech_text,
            "subject": subj.get("title"),
            "category": subj.get("category")
        }

    # 3. Dynamic search across careers as fallback
    matching_careers = []
    for c in _CAREERS:
        name_lower = c.get("name", "").lower()
        skills = [s.lower() for s in c.get("skills", [])]
        if any(w in name_lower or any(w in s for s in skills) for w in q_norm.split() if len(w) > 3):
            matching_careers.append(c)

    if matching_careers:
        top_c = matching_careers[0]
        matching_courses = search_study_resources(top_c["name"], limit=2)
        
        lines = [
            f"### 💡 Career Guidance & Study Path: {top_c['name']}\n",
            f"{top_c.get('description')}\n",
            f"#### Essential Skills to Master:\n",
            f"- **Core Tech:** `{', '.join(top_c.get('skills', [])[:6])}`",
            f"- **Recommended Tools:** `{', '.join(top_c.get('tools', [])[:4])}`\n"
        ]

        if matching_courses:
            lines.append("#### 🌐 Top Online Study Platforms for this Field:\n")
            for crs in matching_courses:
                lines.append(
                    f"- **[{crs['title']}]({crs['url']})** ({crs.get('provider')}) — *{crs.get('cost')}*\n"
                    f"  `Duration:` {crs.get('duration')} | `Difficulty:` {crs.get('difficulty')}"
                )

        lines.append(
            f"\n#### 🛣️ Beginner Recommendation:\n"
            f"Start with **{top_c.get('skills', ['fundamentals'])[0]}** and build a practical portfolio project. "
            f"Ask me for a detailed roadmap or interview questions for {top_c['name']} to continue!"
        )

        full_markdown = "\n".join(lines)
        speech_text = (
            f"For {top_c['name']}, focus on mastering {', '.join(top_c.get('skills', [])[:3])}. "
            f"You can study through online platforms like {matching_courses[0]['provider'] if matching_courses else 'Coursera and edX'}."
        )

        return {
            "intent": "career_guidance",
            "message": full_markdown,
            "speech_text": speech_text,
            "career": top_c["name"]
        }

    return None

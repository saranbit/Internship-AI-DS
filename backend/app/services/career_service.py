import json
from pathlib import Path
from typing import Dict, List, Optional, Any
from backend.app.core.config import CAREERS_FILE, INTERVIEWS_FILE


def load_careers() -> Dict[str, Dict[str, Any]]:
    path = Path(CAREERS_FILE)
    if not path.exists():
        return {}
    with open(path, "r", encoding="utf-8") as f:
        items = json.load(f)
    return {item["name"]: item for item in items}


CAREERS = load_careers()


def reload_careers():
    global CAREERS
    CAREERS = load_careers()
    return len(CAREERS)


def get_all_careers() -> List[Dict[str, Any]]:
    return list(CAREERS.values())


def get_career(identifier: Optional[str]) -> Optional[Dict[str, Any]]:
    if not identifier:
        return None
    normalized = identifier.strip().lower()

    # Direct match on name
    for name, c in CAREERS.items():
        if normalized == name.lower():
            return c

    # Match on slug id
    for c in CAREERS.values():
        if normalized == c.get("id", "").lower():
            return c

    # Match on aliases
    for c in CAREERS.values():
        aliases = [a.lower() for a in c.get("aliases", [])]
        if normalized in aliases:
            return c

    return None


def search_careers(query: str = "", category: str = "") -> List[Dict[str, Any]]:
    results = []
    q = query.strip().lower()
    cat = category.strip().lower()

    for c in CAREERS.values():
        if cat and cat != "all":
            if c.get("category", "").lower() != cat:
                continue

        if not q:
            results.append(c)
            continue

        # Check in name, description, skills, tools, category
        name_match = q in c["name"].lower()
        desc_match = q in c["description"].lower()
        skills_match = any(q in s.lower() for s in c.get("skills", []))
        tools_match = any(q in t.lower() for t in c.get("tools", []))
        alias_match = any(q in a.lower() for a in c.get("aliases", []))

        if name_match or desc_match or skills_match or tools_match or alias_match:
            results.append(c)

    return results


def get_career_categories() -> List[str]:
    cats = set()
    for c in CAREERS.values():
        if "category" in c:
            cats.add(c["category"])
    return sorted(list(cats))


def roadmap_for(career_name: str, level: str = "all") -> Optional[List[Dict[str, Any]]]:
    career = get_career(career_name)
    if not career:
        return None
    roadmap = career.get("roadmap", [])
    if level and level.lower() != "all":
        roadmap = [phase for phase in roadmap if phase.get("level", "").lower() == level.lower()]
    return roadmap


def load_interviews() -> Dict[str, Any]:
    path = Path(INTERVIEWS_FILE)
    if not path.exists():
        return {"common_hr_questions": [], "career_questions": {}}
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


INTERVIEWS_DATA = load_interviews()


def get_interview_questions_for(career_name: str) -> List[Dict[str, Any]]:
    career = get_career(career_name)
    if not career:
        # Fall back to common HR questions
        return INTERVIEWS_DATA.get("common_hr_questions", [])

    c_name = career["name"]
    career_q = INTERVIEWS_DATA.get("career_questions", {}).get(c_name, [])
    common_hr = INTERVIEWS_DATA.get("common_hr_questions", [])

    return career_q + common_hr

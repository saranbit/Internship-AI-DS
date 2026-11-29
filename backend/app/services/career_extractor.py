import re
from typing import Optional, List, Tuple
from backend.app.services.career_service import CAREERS, get_career


def clean_text(text: str) -> str:
    # Retain alphanumeric, spaces, plus signs (like C++), hashes (like C#)
    cleaned = re.sub(r"[^a-zA-Z0-9+#\s]", " ", text.lower())
    return " " + re.sub(r"\s+", " ", cleaned).strip() + " "


def extract_career(text: str) -> Optional[str]:
    """
    Extracts the most prominent career entity from text with word boundary matching.
    Prioritizes longer/more specific alias matches.
    """
    careers = extract_all_careers(text)
    return careers[0] if careers else None


def extract_all_careers(text: str) -> List[str]:
    """
    Extracts all mentioned careers in order of occurrence/specificity.
    Useful for comparisons like 'Compare AI Engineer and Data Scientist'.
    """
    if not text:
        return []

    tokens = clean_text(text)
    matches: List[Tuple[int, int, str]] = []  # (start_index, -len_alias, career_name)

    # Shorthand alias keywords requiring strict word boundary
    boundary_aliases = {
        " ai ": "AI Engineer",
        " ml ": "Machine Learning Engineer",
        " mle ": "Machine Learning Engineer",
        " machine learning ": "Machine Learning Engineer",
        " ds ": "Data Scientist",
        " da ": "Data Analyst",
        " swe ": "Software Engineer",
        " sde ": "Software Engineer",
        " coding ": "Software Engineer",
        " programmer ": "Software Engineer",
        " developer ": "Software Engineer",
        " web developer ": "Full Stack Developer",
        " web dev ": "Web Developer",
        " frontend ": "Frontend Developer",
        " front end ": "Frontend Developer",
        " backend ": "Backend Developer",
        " back end ": "Backend Developer",
        " cybersecurity ": "Cybersecurity Analyst",
        " cyber security ": "Cybersecurity Analyst",
        " devops ": "DevOps Engineer",
        " sre ": "DevOps Engineer",
        " pm ": "Product Manager",
        " dba ": "Database Administrator",
        " cv ": "Computer Vision Engineer",
        " nlp ": "NLP Engineer",
        " qa ": "QA Automation Engineer",
        " sdet ": "QA Automation Engineer",
        " ba ": "Business Analyst",
        " dermatologist ": "Dermatologist",
        " dermatology ": "Dermatologist",
        " skin doctor ": "Dermatologist",
        " cosmetologist ": "Cosmetologist & Aesthetician",
        " aesthetician ": "Cosmetologist & Aesthetician",
        " aesthetics ": "Cosmetologist & Aesthetician",
        " doctor ": "General Physician",
        " physician ": "General Physician",
        " mbbs ": "General Physician",
        " surgeon ": "General & Specialized Surgeon",
        " surgery ": "General & Specialized Surgeon",
        " dentist ": "Dentist (Dental Surgeon)",
        " dental ": "Dentist (Dental Surgeon)",
        " pharmacist ": "Pharmacist & Pharmaceutical Scientist",
        " pharmacy ": "Pharmacist & Pharmaceutical Scientist",
        " psychologist ": "Clinical Psychologist",
        " pilot ": "Commercial Pilot",
        " ca ": "Chartered Accountant (CA)",
        " chartered accountant ": "Chartered Accountant (CA)",
        " investment banker ": "Investment Banker",
        " investment banking ": "Investment Banker",
        " lawyer ": "Corporate Lawyer",
        " corporate lawyer ": "Corporate Lawyer",
        " advocate ": "Corporate Lawyer",
        " ias ": "Civil Services Officer (IAS/IPS)",
        " ips ": "Civil Services Officer (IAS/IPS)",
        " upsc ": "Civil Services Officer (IAS/IPS)",
        " civil services ": "Civil Services Officer (IAS/IPS)",
        " mechanical engineer ": "Mechanical Engineer",
        " mechanical ": "Mechanical Engineer",
        " civil engineer ": "Civil Engineer",
        " aerospace engineer ": "Aerospace Engineer",
        " aerospace ": "Aerospace Engineer",
        " biotechnologist ": "Biotechnologist",
        " biotechnology ": "Biotechnologist",
        " biotech ": "Biotechnologist",
        " management consultant ": "Management Consultant",
        " defense officer ": "Defense Officer (Army, Navy & Air Force)",
        " army ": "Defense Officer (Army, Navy & Air Force)",
        " navy ": "Defense Officer (Army, Navy & Air Force)",
        " air force ": "Defense Officer (Army, Navy & Air Force)",
        " space scientist ": "Space Scientist & Astrophysicist",
        " astrophysicist ": "Space Scientist & Astrophysicist",
        " astronomer ": "Space Scientist & Astrophysicist",
        " film director ": "Film Director & Creative Producer",
        " filmmaker ": "Film Director & Creative Producer",
        " professor ": "University Professor & Academic Researcher",
    }

    # 1. Check boundary aliases first so prioritized mappings (e.g. web developer -> Full Stack Developer) apply
    for alias_with_space, career_name in boundary_aliases.items():
        stripped_alias = alias_with_space.strip()
        pattern = r"\b" + re.escape(stripped_alias) + r"\b"
        for m in re.finditer(pattern, tokens):
            c = get_career(career_name)
            if c:
                matches.append((m.start(), -len(stripped_alias) - 10, c["name"]))

    # 2. Check full career names and all their defined aliases
    for name, career_obj in CAREERS.items():
        all_aliases = [name.lower()] + [a.lower() for a in career_obj.get("aliases", [])]
        for alias in set(all_aliases):
            alias_pattern = r"\b" + re.escape(alias) + r"\b"
            for m in re.finditer(alias_pattern, tokens):
                matches.append((m.start(), -len(alias), name))

    if not matches:
        return []

    # Sort matches by start position first, then by longer alias match
    matches.sort(key=lambda x: (x[0], x[1]))

    # Deduplicate while preserving order
    seen = set()
    ordered_careers = []
    for _, _, career_name in matches:
        if career_name not in seen:
            seen.add(career_name)
            ordered_careers.append(career_name)

    return ordered_careers

from datetime import datetime
from typing import Dict, Any, Optional, List
from backend.app.services.nlp_engine import detect_intent, extract_skills_from_text, normalize_text
from backend.app.services.career_extractor import extract_career, extract_all_careers
from backend.app.services.career_service import CAREERS, get_career, get_all_careers
from backend.app.database.db import (
    get_session_context,
    update_session_context,
    save_message,
)
from backend.app.services.voice_service import clean_text_for_speech
from backend.app.services.rag_engine import generate_rag_answer, search_study_resources, search_subject_knowledge
from backend.app.services.education_pathways import get_specialized_pathway_response
from backend.app.services.gemini_service import generate_gemini_response


def generate_response(message: str, session_id: str = "default") -> Dict[str, Any]:
    norm_msg = normalize_text(message)
    intent = detect_intent(message)
    detected_careers = extract_all_careers(message)
    detected_skills = extract_skills_from_text(message)
    context = get_session_context(session_id)

    last_career = context.get("last_career")
    known_skills = context.get("known_skills", [])

    # Update known skills if detected in user message
    if detected_skills:
        update_session_context(session_id, add_skills=detected_skills)
        known_skills = list(set(known_skills + detected_skills))

    # Resolve active career: prioritize detected career, otherwise carry over last mentioned career
    primary_career = detected_careers[0] if detected_careers else None
    if not primary_career and last_career:
        # Carry over context unless user is explicitly asking for general commands
        if intent not in ("greeting", "goodbye", "help", "list_careers", "career_recommendation", "study_resources", "concept_explanation", "career_doubt"):
            primary_career = last_career

    # Response generation logic
    markdown_response = ""
    speech_response = ""
    related_careers: List[str] = []

    # Priority 0: Specialized Education & Alternative Pathway Query (e.g. Dermatologist without NEET, Commerce to CS)
    pathway_res = get_specialized_pathway_response(message)
    if pathway_res:
        markdown_response = pathway_res["message"]
        speech_response = pathway_res["speech_text"]
        intent = pathway_res.get("intent", intent)
        if "career" in pathway_res and not primary_career:
            primary_career = pathway_res["career"]

    # Case 0: Explicit Career Comparison with 2 detected careers
    elif intent == "career_comparison" and len(detected_careers) >= 2:
        c1 = get_career(detected_careers[0])
        c2 = get_career(detected_careers[1])
        if c1 and c2:
            markdown_response = (
                f"### ⚖️ Career Comparison: {c1['name']} vs. {c2['name']}\n\n"
                f"| Aspect | {c1['name']} | {c2['name']} |\n"
                f"| :--- | :--- | :--- |\n"
                f"| **Core Focus** | {c1['description'][:90]}... | {c2['description'][:90]}... |\n"
                f"| **Primary Category** | {c1.get('category')} | {c2.get('category')} |\n"
                f"| **Core Technologies** | {', '.join(c1.get('skills', [])[:4])} | {', '.join(c2.get('skills', [])[:4])} |\n"
                f"| **Tools** | {', '.join(c1.get('tools', [])[:4])} | {', '.join(c2.get('tools', [])[:4])} |\n"
                f"| **Approx. Salary (India)** | {c1.get('salary', {}).get('range_inr', 'Varies')} | {c2.get('salary', {}).get('range_inr', 'Varies')} |\n\n"
                f"#### Key Distinctions:\n"
                f"- **{c1['name']}** emphasizes system integration, scalable inference, and software deployment.\n"
                f"- **{c2['name']}** emphasizes hypothesis testing, exploratory data modeling, and business insights.\n\n"
                f"*Which of these two aligns closer with your personal interests?*"
            )
            speech_response = (
                f"Comparing {c1['name']} and {c2['name']}. {c1['name']} focuses primarily on {', '.join(c1.get('skills', [])[:3])}, "
                f"while {c2['name']} focuses on {', '.join(c2.get('skills', [])[:3])}. Both offer high market demand and competitive salaries."
            )
            related_careers = [c1["name"], c2["name"]]

    # Check for direct subject knowledge or conceptual query (RAG)
    elif search_subject_knowledge(message):
        rag_res = generate_rag_answer(message)
        if rag_res:
            markdown_response = rag_res["message"]
            speech_response = rag_res["speech_text"]
            intent = rag_res.get("intent", "concept_explanation")

    # Case 1: Greeting
    elif intent == "greeting":
        markdown_response = (
            "### 👋 Welcome to CareerVoice AI!\n\n"
            "I am your intelligent career counselor. You can speak or type to explore:\n"
            "- **Career Discovery:** Learn about software engineering, data science, AI, cloud, design, and 20+ fields.\n"
            "- **Skill Requirements & Roadmaps:** Step-by-step progressive learning paths from beginner to senior.\n"
            "- **Salary Insights & Job Outlook:** Grounded industry compensation benchmarks.\n"
            "- **Resume & Interview Guidance:** ATS-friendly advice, tailored project bullets, and practice questions.\n\n"
            "**What career path or technology are you curious about today?**"
        )
        speech_response = "Welcome to CareerVoice AI! Ask me about any technology career, learning roadmaps, skills, salaries, or interview preparation."

    # Case 2: Goodbye
    elif intent == "goodbye":
        markdown_response = (
            "### 👋 Best of luck on your professional journey!\n\n"
            "Remember: consistent daily practice and building real portfolio projects are your best assets. "
            "Whenever you need further career insights or interview practice, I'll be here. Take care!"
        )
        speech_response = "Best of luck on your professional journey! Feel free to return anytime you need career guidance."

    # Case 3: Help / Capabilities
    elif intent == "help":
        markdown_response = (
            "### 🧭 How CareerVoice AI Can Help You\n\n"
            "Here are example questions you can ask me by voice or text:\n\n"
            "1. **Explore a role:** *\"What does a Machine Learning Engineer do?\"*\n"
            "2. **Skills to study:** *\"What skills do I need for Full Stack Development?\"*\n"
            "3. **Salary benchmarks:** *\"What is the expected salary for a Cloud Engineer?\"*\n"
            "4. **Learning path:** *\"Give me a roadmap to become an AI Engineer.\"*\n"
            "5. **Career comparison:** *\"Compare Data Science and AI Engineering.\"*\n"
            "6. **Contextual follow-ups:** *\"I know Python and SQL. What should I learn next for Data Science?\"*\n"
            "7. **Preparation:** *\"How do I prepare for my first tech internship?\"*"
        )
        speech_response = "You can ask me about career responsibilities, required skills, learning roadmaps, salary ranges, career comparisons, and interview preparation."

    # Case 4: List Careers
    elif intent == "list_careers":
        all_c = get_all_careers()
        by_category: Dict[str, List[str]] = {}
        for c in all_c:
            cat = c.get("category", "Other")
            by_category.setdefault(cat, []).append(c["name"])

        lines = ["### 🌐 Supported Technology Careers\n"]
        for cat, names in by_category.items():
            lines.append(f"**{cat}:**\n" + ", ".join(names) + "\n")
        lines.append("\n*Ask me about any specific career above to dive into skills, roadmaps, and salaries!*")
        markdown_response = "\n".join(lines)
        speech_response = f"I support guidance across 25 career paths in Artificial Intelligence, Software Engineering, Cloud, Cybersecurity, and Product Design."

    # Case 5: Career Comparison (e.g. Compare AI Engineer and Data Scientist)
    elif intent == "career_comparison" and len(detected_careers) >= 2:
        c1 = get_career(detected_careers[0])
        c2 = get_career(detected_careers[1])
        if c1 and c2:
            markdown_response = (
                f"### ⚖️ Career Comparison: {c1['name']} vs. {c2['name']}\n\n"
                f"| Aspect | {c1['name']} | {c2['name']} |\n"
                f"| :--- | :--- | :--- |\n"
                f"| **Core Focus** | {c1['description'][:90]}... | {c2['description'][:90]}... |\n"
                f"| **Primary Category** | {c1.get('category')} | {c2.get('category')} |\n"
                f"| **Core Technologies** | {', '.join(c1.get('skills', [])[:4])} | {', '.join(c2.get('skills', [])[:4])} |\n"
                f"| **Tools** | {', '.join(c1.get('tools', [])[:4])} | {', '.join(c2.get('tools', [])[:4])} |\n"
                f"| **Approx. Salary (India)** | {c1.get('salary', {}).get('range_inr', 'Varies')} | {c2.get('salary', {}).get('range_inr', 'Varies')} |\n\n"
                f"#### Key Distinctions:\n"
                f"- **{c1['name']}** emphasizes system integration, scalable inference, and software deployment.\n"
                f"- **{c2['name']}** emphasizes hypothesis testing, exploratory data modeling, and business insights.\n\n"
                f"*Which of these two aligns closer with your personal interests?*"
            )
            speech_response = (
                f"Comparing {c1['name']} and {c2['name']}. {c1['name']} focuses primarily on {', '.join(c1.get('skills', [])[:3])}, "
                f"while {c2['name']} focuses on {', '.join(c2.get('skills', [])[:3])}. Both offer high market demand and competitive salaries."
            )
            related_careers = [c1["name"], c2["name"]]

    # Case 6: Career Recommendation prompt with missing context
    elif intent == "career_recommendation" and not primary_career and not known_skills:
        markdown_response = (
            "### 🎯 Personalized Career Recommendation\n\n"
            "To give you a precise, tailored recommendation, tell me a little about yourself:\n"
            "1. **What programming languages or tools do you already know?** (e.g., Python, HTML, Java, Excel)\n"
            "2. **What kinds of problems excite you?** (e.g., building web apps, machine learning, visual design, cybersecurity)\n"
            "3. **What is your educational background or current major?**\n\n"
            "*Alternatively, visit the **Career Recommendations** tab on the left for our comprehensive questionnaire!*"
        )
        speech_response = "To recommend the best career for you, please tell me what skills you currently know and what kind of projects excite you."

    # Case 7: Internship Guidance
    elif intent == "internship_guidance":
        career_focus = primary_career or "Software Engineering"
        markdown_response = (
            f"### 🎓 Internship Preparation Guide ({career_focus})\n\n"
            "Landing your first internship requires demonstrable evidence of your skills:\n\n"
            "1. **Build 2 Non-Trivial Portfolio Projects:** Avoid generic tutorial copies (like simple to-do apps). Build a real-world tool with authentication, clean UI, and persistent database storage.\n"
            "2. **GitHub Cleanliness:** Write descriptive READMEs with architecture diagrams, setup instructions, and live demo links.\n"
            "3. **Resume Impact:** Keep your resume to 1 page. Highlight what technologies you used, the problem solved, and any measurable metric.\n"
            "4. **Targeted Networking:** Connect with campus alumni and engineering managers on LinkedIn with polite, tailored notes showcasing your project work."
        )
        speech_response = f"To land a {career_focus} internship, focus on building 2 high-quality portfolio projects with clean GitHub READMEs, a one-page ATS-friendly resume, and practicing core technical interview questions."

    # Case 7b: Study Resources, Concept Doubts, or Career Transitions (RAG)
    elif intent in ("study_resources", "concept_explanation", "career_doubt"):
        rag_res = generate_rag_answer(message)
        if rag_res:
            markdown_response = rag_res["message"]
            speech_response = rag_res["speech_text"]
            if "career" in rag_res:
                primary_career = rag_res["career"]

    # Case 8: When a career is identified (or carried over from context)
    elif primary_career:
        c = get_career(primary_career)
        if not c:
            markdown_response = f"I recognized the career '{primary_career}', but detailed records are currently unavailable. Please ask about another tech career."
            speech_response = f"I'm sorry, I could not find information on {primary_career}."
        else:
            related_careers = c.get("related_careers", [])

            # Check if user mentioned existing skills as follow-up:
            # E.g. Context was Data Scientist, now user says: "I know Python basics"
            if detected_skills and intent in ("skills", "career_path", "unknown"):
                overlapping = [s for s in c.get("skills", []) if any(ds.lower() in s.lower() for ds in detected_skills)]
                missing_next = [s for s in c.get("skills", []) if not any(ds.lower() in s.lower() for ds in detected_skills)][:4]

                markdown_response = (
                    f"### 🚀 Next Steps for {c['name']}\n\n"
                    f"Since you already know **{', '.join(detected_skills)}**, you have a strong starting foundation!\n\n"
                    f"#### Recommended Immediate Next Steps:\n"
                    + "\n".join([f"- **Learn {s}:** Essential for core {c['name']} pipelines and industry projects." for s in missing_next])
                    + f"\n\n#### Recommended Next Project:\n"
                    f"- **{c.get('projects', {}).get('beginner', [{}])[0].get('title', 'Hands-on Project')}:** "
                    f"{c.get('projects', {}).get('beginner', [{}])[0].get('description', 'Build a real-world starter project.')}\n\n"
                    f"*Would you like a step-by-step roadmap or salary insights for {c['name']}?*"
                )
                speech_response = (
                    f"Since you already have foundations in {', '.join(detected_skills)}, your next priorities for {c['name']} "
                    f"are {', '.join(missing_next[:3])}. Building a focused starter project will solidify these concepts."
                )

            elif intent == "salary":
                sal = c.get("salary", {})
                markdown_response = (
                    f"### 💰 Salary Insights: {c['name']}\n\n"
                    f"- **India Range:** `{sal.get('range_inr', '₹6 LPA – ₹28 LPA')}`\n"
                    f"- **US / Global Range:** `{sal.get('range_usd', '$80,000 – $180,000')}`\n\n"
                    f"#### Approximate Experience Breakdown:\n"
                    f"- **Entry-Level (0-2 yrs):** {sal.get('experience_breakdown', {}).get('entry', 'Varies')}\n"
                    f"- **Mid-Level (2-5 yrs):** {sal.get('experience_breakdown', {}).get('mid', 'Varies')}\n"
                    f"- **Senior Level (5+ yrs):** {sal.get('experience_breakdown', {}).get('senior', 'Varies')}\n\n"
                    f"> ℹ️ *Disclaimer: {sal.get('disclaimer', 'Salary figures vary based on geography and market conditions.')}*"
                )
                speech_response = (
                    f"The estimated salary for a {c['name']} ranges from {sal.get('range_inr')} in India, or {sal.get('range_usd')} globally, "
                    f"depending on experience and location."
                )

            elif intent == "skills":
                t_skills = c.get("technical_skills", {})
                markdown_response = (
                    f"### 🛠️ Required Skills for {c['name']}\n\n"
                    f"#### 1. Core Technical Stack\n"
                    f"{', '.join(c.get('skills', []))}\n\n"
                    f"#### 2. Staged Progression\n"
                    f"- **Beginner Foundation:** {', '.join(t_skills.get('beginner', []))}\n"
                    f"- **Intermediate Proficiency:** {', '.join(t_skills.get('intermediate', []))}\n"
                    f"- **Advanced / Production:** {', '.join(t_skills.get('advanced', []))}\n\n"
                    f"#### 3. Essential Tools\n"
                    f"{', '.join(c.get('tools', []))}\n\n"
                    f"#### 4. Soft Skills\n"
                    f"{', '.join(c.get('soft_skills', []))}"
                )
                speech_response = (
                    f"To become a {c['name']}, your primary focus should be {', '.join(c.get('skills', [])[:4])}, "
                    f"along with tools like {', '.join(c.get('tools', [])[:3])}."
                )

            elif intent == "career_path":
                roadmap = c.get("roadmap", [])
                lines = [f"### 🗺️ Learning Roadmap: {c['name']}\n"]
                for phase in roadmap:
                    lines.append(f"#### {phase['phase']}: {phase['title']} ({phase['duration']})")
                    lines.append(f"*{phase['description']}*\n")
                lines.append(f"\n*You can track your individual progress on these phases in the **Roadmaps** tab!*")
                markdown_response = "\n".join(lines)
                speech_response = f"Here is the progressive learning roadmap for {c['name']}, spanning foundational programming through advanced production architecture."

            elif intent == "education":
                markdown_response = (
                    f"### 🎓 Education Guidance for {c['name']}\n\n"
                    f"**Formal Education:** {c.get('education')}\n\n"
                    f"#### Alternative Pathways:\n"
                    f"- **Self-Taught / Portfolio-First:** Employers increasingly prioritize live GitHub projects, deployed applications, and open-source contributions over formal degrees.\n"
                    f"- **Recommended Certifications:**\n"
                    + "\n".join([f"  - {cert}" for cert in c.get("certifications", ["Industry certifications help validate proficiency."])])
                )
                speech_response = f"For {c['name']}, standard education includes a computer science or related degree, but strong portfolio projects and certifications are equally valued."

            elif intent == "career_growth":
                markdown_response = (
                    f"### 📈 Career Growth & Outlook: {c['name']}\n\n"
                    f"**Market Outlook:** {c.get('market_outlook')}\n\n"
                    f"#### Typical Career Progression:\n"
                    + "\n".join([f"{i+1}. {step}" for i, step in enumerate(c.get("career_progression", []))])
                    + "\n\n#### Possible Job Titles:\n"
                    + ", ".join(c.get("job_titles", []))
                )
                speech_response = f"The career growth for {c['name']} is strong. {c.get('market_outlook')}"

            elif intent == "resume_guidance":
                markdown_response = (
                    f"### 📄 Resume Guidance for {c['name']}\n\n"
                    f"1. **Lead with Core Keywords:** Ensure your skills section features: `{', '.join(c.get('skills', [])[:5])}`.\n"
                    f"2. **Use Action Verbs with Metrics:** Frame your accomplishments using formulas like: *'Engineered a {c['name']} pipeline utilizing {c.get('skills', ['code'])[0]}, reducing processing overhead by 30%.'*\n"
                    f"3. **Highlight Key Projects:** Include 2 structured projects from our database:\n"
                    + "\n".join([f"   - **{p['title']}:** {p['description']}" for p in c.get("projects", {}).get("intermediate", [])[:2]])
                    + "\n\n*Check out our **Resume Assistant** page to analyze your full resume text!*"
                )
                speech_response = f"For your {c['name']} resume, prominently feature {', '.join(c.get('skills', [])[:3])} and describe projects with quantifiable outcomes."

            elif intent == "interview_preparation":
                faqs = c.get("faqs", [])
                lines = [f"### 💼 Interview Preparation: {c['name']}\n"]
                lines.append("Key technical focus areas often include system fundamentals, trade-off explanations, and practical debugging.\n")
                if faqs:
                    lines.append("#### Common Discussion Questions:")
                    for f in faqs[:2]:
                        lines.append(f"**Q: {f['question']}**\n> {f['answer']}\n")
                lines.append(f"*Head over to our **Interview Lab** to practice realistic technical and HR questions with instant scoring feedback!*")
                markdown_response = "\n".join(lines)
                speech_response = f"When preparing for {c['name']} interviews, master core fundamentals in {', '.join(c.get('skills', [])[:3])} and be ready to explain architectural trade-offs."

            else:  # career_info or general fallback about this career
                markdown_response = (
                    f"### 📌 {c['name']}\n\n"
                    f"**Category:** {c.get('category')}  \n"
                    f"**Overview:** {c.get('description')}\n\n"
                    f"#### Key Responsibilities:\n"
                    + "\n".join([f"- {r}" for r in c.get("responsibilities", [])[:4]])
                    + f"\n\n#### Core Skills: `{', '.join(c.get('skills', [])[:6])}`\n"
                    f"#### Typical Compensation: `{c.get('salary', {}).get('range_inr', 'Competitive')}`\n\n"
                    f"*Ask me for a detailed roadmap, salary breakdown, or interview tips for {c['name']}!*"
                )
                speech_response = f"{c['name']} in the {c.get('category')} domain. {c.get('description')}"

    # Check RAG Engine if no markdown_response generated yet or intent is study/concept/doubt
    if not markdown_response or intent in ("study_resources", "concept_explanation", "career_doubt"):
        rag_result = generate_rag_answer(message)
        if rag_result:
            markdown_response = rag_result["message"]
            speech_response = rag_result["speech_text"]
            if "career" in rag_result:
                primary_career = rag_result["career"]
            if "intent" in rag_result:
                intent = rag_result["intent"]

    # Check Gemini AI if no markdown_response generated yet or intent is unknown/doubt
    ai_source = "offline"
    if not markdown_response or intent in ("unknown", "career_doubt", "career_recommendation"):
        c_obj = get_career(primary_career) if primary_career else None
        gemini_res = generate_gemini_response(message, career_context=c_obj)
        if gemini_res:
            markdown_response = gemini_res["message"]
            speech_response = gemini_res["speech_text"]
            ai_source = "gemini"
            if intent == "unknown":
                intent = "career_counseling"

    # Case 9: Offline fallback (only if both rule engine, RAG, and Gemini were unavailable)
    if not markdown_response:
        markdown_response = (
            "### 🧭 CareerVoice AI Guidance\n\n"
            "I provide comprehensive guidance, roadmaps, and educational pathways across **45+ careers** spanning "
            "Technology, Medicine & Healthcare, Engineering, Aviation & Defense, Commerce, Law, and Science.\n\n"
            "Try asking questions like:\n"
            "- *\"How do I become an AI Engineer or Data Scientist?\"*\n"
            "- *\"How to become a dermatologist without NEET?\"*\n"
            "- *\"What is the roadmap to become a Commercial Pilot after 12th?\"*\n"
            "- *\"Can a commerce student become a software developer?\"*\n"
            "- *\"Compare Mechanical Engineer and Aerospace Engineer.\"*"
        )
        speech_response = "I can guide you on roadmaps, entrance exams, and salaries across over 45 careers including software, medicine, aviation, engineering, and finance."

    # Finalize speech text
    if not speech_response:
        speech_response = clean_text_for_speech(markdown_response)[:300]

    # Save to SQLite conversation memory
    save_message(session_id, "user", message)
    save_message(
        session_id=session_id,
        role="assistant",
        content=markdown_response,
        speech_text=speech_response,
        intent=intent,
        career=primary_career
    )

    # Update context with current career & intent
    if primary_career or intent:
        update_session_context(
            session_id=session_id,
            last_career=primary_career,
            last_intent=intent
        )

    timestamp = datetime.utcnow().isoformat() + "Z"

    return {
        "session_id": session_id,
        "message": markdown_response,
        "speech_text": speech_response,
        "intent": intent,
        "career": primary_career,
        "related_careers": related_careers,
        "source": ai_source,
        "timestamp": timestamp
    }

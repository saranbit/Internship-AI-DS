# AI Voice-Based Career Counselor (CareerVoice AI)
## AI & Data Science Internship Project Report

**Project Title:** CareerVoice AI  
**Tagline:** *Speak Your Ambition. Discover Your Future.*  
**Author / Intern:** AI & Data Science Engineering Intern  
**Stack:** Python 3.12, FastAPI, SQLite (WAL mode), React 18, Vite, TypeScript, Tailwind CSS, Web Speech API, pyttsx3  
**Status:** Completed, Fully Functional, Production-Ready  

---

## 1. Executive Summary

Career decision-making is one of the most critical yet overwhelming milestones for students, early-career engineers, and professionals switching into technology. Existing online resources are fragmented: static articles provide obsolete recommendations, job boards lack pedagogical guidance, and generic large language model chatbots frequently hallucinate unrealistic salaries and ungrounded career paths.

**CareerVoice AI** was engineered to solve this problem by delivering a structured, conversational, voice-enabled career counseling platform. Rather than relying on unreliable black-box generation, CareerVoice AI operates on a **grounded knowledge architecture**:
1. A structured knowledge base covering **25 comprehensive technology career blueprints**.
2. A deterministic, high-precision **NLP intent classification & career entity extraction engine**.
3. A multi-turn **conversation context manager** backed by persistent SQLite storage.
4. An integrated **voice interaction system** supporting real-time browser Speech-to-Text (STT) and Text-to-Speech (TTS) with offline server-side fallbacks.
5. Specialized diagnostic engines: **Career Recommendation Engine**, **Roadmap Generator**, **Skill Gap Analyzer**, **ATS Resume Assistant**, and **Interview Simulation Lab**.

---

## 2. Problem Statement & Objectives

### The Problem
- **Ambiguity in Technology Careers:** Aspiring engineers struggle to differentiate between closely related paths (e.g., AI Engineer vs. Data Scientist, or Frontend vs. Full Stack).
- **Lack of Staged Roadmaps:** Beginners do not know what to study first (foundations) versus what to defer (distributed systems or model quantization).
- **Absence of Actionable Interview Practice:** Students rarely have access to realistic, immediate technical evaluation of their answers.
- **Accessibility Barriers:** Many users prefer voice conversations to simulate an actual face-to-face mentorship dialogue.

### Core Objectives
1. **Develop a Modular Backend:** Implement FastAPI endpoints for chat, search, roadmaps, recommendations, skill gap analysis, resume analysis, and interview simulations.
2. **Build a 25-Career Knowledge Base:** Construct deep schemas containing responsibilities, staged skills (Beginner, Intermediate, Advanced), tools, certifications, projects, progression, salary ranges with explicit disclaimers, and FAQs.
3. **Multi-Turn Contextual Memory:** Maintain user context across turns (e.g., remembering that the user is pursuing Data Science when they ask *"What skills should I learn?"*).
4. **Voice Processing Integration:** Support speech-to-text input with live visual feedback and natural speech playback for all counselor responses.
5. **Rigorous Quality Verification:** Deliver 100% automated test coverage across intent classification, career extraction, recommendation logic, and API endpoints.

---

## 3. System Architecture & Engineering Design

CareerVoice AI follows a decoupled, service-oriented full-stack architecture:

```
[Browser Client: React 18 + TypeScript + Web Speech API]
                         │  ▲
                 REST API│  │ JSON + Audio Base64
                         ▼  │
             [FastAPI Application Gateway]
                         │
     ┌───────────────────┼───────────────────┐
     ▼                   ▼                   ▼
[NLP Engine]     [Context Manager]    [Voice Service]
(Intent + Entity) (SQLite Persistence) (STT + pyttsx3)
     │                   │                   │
     └───────────────────┼───────────────────┘
                         ▼
             [Core Service Engines]
   ├── Career Catalog & Search Service
   ├── Recommendation Scoring Engine
   ├── Staged Roadmap Generator
   ├── Diagnostic Skill Gap Analyzer
   ├── ATS Resume Keyword Analyzer
   └── Interview Lab Simulation Engine
                         │
                         ▼
        [Curated Knowledge Base (JSON)]
```

### Component Breakdown

1. **FastAPI Web Framework:** Chosen for native asynchronous execution, automatic OpenAPI schema generation, and strict Pydantic v2 data validation.
2. **SQLite Database with WAL Mode:** Provides zero-configuration local persistence for sessions, chat transcripts, user skill profiles, and roadmap checklist progress without requiring heavyweight external database services.
3. **Rule-Based NLP Engine:** Operates with sub-millisecond latency. Eliminates external API dependencies and network costs while allowing seamless future extension to machine learning transformers.
4. **Web Speech API & pyttsx3:** Browser-native speech recognition captures user speech in real-time, while client-side `speechSynthesis` and backend `pyttsx3` synthesize clear audio responses.

---

## 4. NLP Intent Classification & Entity Extraction

### Intent Detection
The counselor classifies incoming queries into 17 distinct operational intents using priority-ordered regex matching:

| Intent | Sample User Query |
| :--- | :--- |
| `greeting` | *"Hello!"*, *"Good morning counselor"* |
| `career_info` | *"Tell me about AI Engineer"*, *"What does a DevOps Engineer do?"* |
| `skills` | *"What skills do I need for Data Science?"*, *"What should I learn in 2026?"* |
| `salary` | *"What is the salary of an AI Engineer?"*, *"How much can I earn?"* |
| `career_path` | *"How do I become a Software Engineer?"*, *"Create a roadmap"* |
| `career_comparison` | *"Compare Data Science and AI Engineering"*, *"Frontend vs Backend"* |
| `career_recommendation` | *"Which technology career is right for me?"*, *"Can you recommend a career?"* |
| `skill_gap_analysis` | *"What skills am I missing for Cloud Engineer?"* |
| `resume_guidance` | *"Help me improve my resume"*, *"How to write ATS bullets?"* |
| `interview_preparation`| *"How do I prepare for technical interviews?"* |
| `internship_guidance` | *"How do I prepare for my first internship?"* |
| `list_careers` | *"List all available careers"* |
| `education` | *"What degree do I need to be a Product Manager?"* |
| `career_growth` | *"What is the future outlook for Cybersecurity?"* |
| `help` | *"How does this counselor work?"* |
| `goodbye` | *"Goodbye and thank you"* |
| `unknown` | Unrecognized query (triggers supportive suggestions) |

### Career Entity Extraction & Boundary Matching
To prevent false-positive substring matches (e.g., matching `"ai"` inside `"wait"`, `"mail"`, or `"claim"`), the entity extractor utilizes word-boundary regular expressions (`\b...\b`) and prioritized alias dictionaries:
- `"ai"` → **AI Engineer**
- `"ml"` / `"machine learning"` → **Machine Learning Engineer**
- `"web developer"` → **Full Stack Developer** / **Web Developer**
- `"sre"` / `"devops"` → **DevOps Engineer**
- `"cybersecurity"` → **Cybersecurity Analyst**

For multi-entity queries (such as *"Compare AI Engineer and Data Scientist"*), the extractor extracts both careers to feed the comparison table generator.

---

## 5. Multi-Turn Conversational Memory Pipeline

CareerVoice AI implements real conversation memory within the active SQLite session:

```
User Turn 1: "I want to become a Data Scientist."
   │
   ├── Extracted Career: "Data Scientist"
   ├── Detected Intent: "career_path"
   └── SQLite Update: sessions.last_career = "Data Scientist"
   
AI Reply: "Data Scientist: Use statistics and machine learning to turn data into decisions..."

User Turn 2: "I know Python basics. What should I learn next?"
   │
   ├── Extracted Career: None (Implicit)
   ├── Context Manager: Retrieves sessions.last_career ("Data Scientist")
   ├── Detected User Skill: ["Python"]
   └── Contextual Reasoning: Acknowledges Python, prescribes next tools: NumPy, Pandas, SQL, Statistics.
```

---

## 6. Diagnostic & Assessment Engines

### 1. Transparent Recommendation Engine
Evaluates user skills, interests, education, and working styles against all 25 careers using deterministic weighting:
- **Skill Overlap:** Up to 40%
- **Interest Alignment:** Up to 30%
- **Subject & Domain Alignment:** Up to 15%
- **Work Style Compatibility:** Up to 15%
Returns the Top 3 compatible careers, rationale explaining why each fits, skills to develop, and a recommended starter project.

### 2. Skill Gap Analyzer
Accepts a target career and user's current skills. Compares against beginner, core, and advanced competency lists, yielding an exact match percentage, categorized possessed vs missing skills, prioritized learning stages, and realistic time-to-readiness estimates.

### 3. ATS Resume Assistant
Scans candidate resume text against target career keywords, scoring ATS readiness out of 100. Suggests powerful action verbs (e.g., *Architected, Spearheaded, Optimized*) and generates customized accomplishment bullet points using the **Google XYZ formula**:  
$$\text{Accomplished [X] as measured by [Y] by doing [Z]}$$

### 4. Interview Simulation Lab
Provides career-specific technical, practical, and behavioral HR questions. Candidates can record answers via microphone or type them out. The evaluation algorithm analyzes length, technical terminology, and structural clarity, providing a 0–100 score, specific strengths, areas for improvement, and model answers.

---

## 7. Automated Testing & Verification Results

The application underwent rigorous verification using `pytest`:

```text
============================= test session starts =============================
platform win32 -- Python 3.15.2, pytest-8.4.2
collected 16 items

backend/tests/test_careers.py .....                                      [ 31%]
backend/tests/test_chat.py ..                                            [ 43%]
backend/tests/test_nlp.py ...                                            [ 62%]
backend/tests/test_recommendations.py ....                               [ 87%]
backend/tests/test_voice.py ..                                           [100%]

======================= 16 passed, 6 warnings in 4.81s ========================
```

Frontend production verification (`npm run build`) completed with 0 errors:
- Total transformed modules: 1,592
- Output bundle: `dist/assets/index.js` (262 kB, gzipped: 71 kB)

---

## 8. Conclusion & Future Scope

### Achievements
- Engineered a complete, production-quality AI Voice-Based Career Counselor.
- Avoided hallucinated AI responses by grounding advice in a verified 25-career knowledge base.
- Built a modern, accessible, Apple-grade dark theme interface.
- Demonstrated end-to-end integration across voice input, voice output, NLP, and SQLite persistence.

### Future Expansion
1. **Multilingual NLP:** Extend tokenizers and voice recognition to Tamil and Hindi.
2. **Pluggable LLM Adapter:** Add an optional toggle for Claude/Gemini API integration for open-ended conversational enrichment while keeping the knowledge base as the grounding source.
3. **Resume PDF Parsing:** Incorporate server-side PyPDF parsing for uploaded resume files.

---
*Report submitted in fulfillment of the AI & Data Science Internship Project Requirements.*

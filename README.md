# CareerVoice AI

> **"Speak Your Ambition. Discover Your Future."**

[![FastAPI](https://img.shields.io/badge/FastAPI-0.115+-009688.svg?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com)
[![Python](https://img.shields.io/badge/Python-3.12%2B-3776AB.svg?logo=python&logoColor=white)](https://python.org)
[![React](https://img.shields.io/badge/React-18.3+-61DAFB.svg?logo=react&logoColor=black)](https://react.dev)
[![TypeScript](https://img.shields.io/badge/TypeScript-5.6+-3178C6.svg?logo=typescript&logoColor=white)](https://www.typescriptlang.org)
[![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-3.4+-06B6D4.svg?logo=tailwindcss&logoColor=white)](https://tailwindcss.com)
[![SQLite](https://img.shields.io/badge/SQLite-WAL_Mode-003B57.svg?logo=sqlite&logoColor=white)](https://sqlite.org)
[![Tests](https://img.shields.io/badge/pytest-Passing-brightgreen.svg?logo=pytest&logoColor=white)](https://docs.pytest.org)

An intelligent, full-stack, voice-enabled AI Career Counselor web application engineered as part of an **AI & Data Science Internship**. Built with a Python FastAPI backend, modular rule-based NLP intent classification, career entity extraction, multi-turn conversational memory, SQLite persistence, and a polished React + TypeScript frontend adhering to Apple-grade dark aesthetics.

---

## 🌟 Highlights & Capabilities

- 🎙️ **Real-Time Voice & Text Chat:** Interactive conversational AI counselor powered by Google Gemini 3.5 Flash Lite, Web Speech API (STT & TTS) with natural female voice priority, and offline RAG fallback.
- 🧠 **Context-Aware Multi-Turn Memory:** Retains user goals, active target career, and acquired skills across follow-up turns stored persistently in SQLite with multi-user isolation.
- 🧭 **Universal Career Explorer (46+ Detailed Blueprints):** Deep catalog spanning Artificial Intelligence, Medicine & Healthcare (Dermatologist, Physician, Surgeon, Dentist), Aviation & Defense (Commercial Pilot, Military Officer), Engineering (Mechanical, Civil, Aerospace), Commerce & Finance (Chartered Accountant, Investment Banker), Law (Corporate Lawyer, Civil Services), and Science (Space Scientist, Biotechnologist).
- ⚖️ **Educational Pathways & Regulatory Precision:** Handles high-stakes questions with regulatory accuracy (e.g. *How to become a dermatologist without NEET*, *Commerce to Software Engineering*, *Commercial Pilot after 12th*).
- 🗺️ **Interactive Learning Roadmaps:** Staged progression paths (Beginner, Intermediate, Advanced) with interactive checklist persistence.
- 🎯 **Smart Career Recommendations:** Multi-criteria scoring matching user interests, education, current skills, and working styles without artificial black-box hallucinations.
- 📊 **Targeted Skill Gap Analysis:** Highlights possessed skills vs missing competencies prioritized into structured learning phases with curated projects.
- 📄 **ATS Resume File Upload & Assistant:** Drag-and-drop parser supporting `.pdf`, `.docx`, and `.txt` files with keyword scoring, XYZ bullet points, and Gemini AI recruiter critique.
- 🔒 **Multi-User Authentication:** Instant Guest Mode, Email/Password Registration and Login, and session persistence.
- 🎨 **7-Theme Color System:** High-contrast WCAG-compliant themes (Midnight, Emerald, Ocean, Violet, Rose, Amber, Light).
- 💼 **Interview Simulation Lab:** Career-specific technical and behavioral questions with instant speech or text answer evaluation, scoring, and sample reference answers.

---

## 🏛️ System Architecture

```mermaid
flowchart TD
    User([User Voice or Text Input])
    
    subgraph Frontend["React 18 + TypeScript Client"]
        WebSpeech[Web Speech API: STT & TTS]
        UIState[Zustand / React State]
        Views[Dashboard, Counselor, Explorer, Roadmaps, Lab]
    end

    subgraph Backend["FastAPI REST Application"]
        Router[FastAPI API Router]
        NLPEngine[NLP Intent Classification & Normalization]
        EntityExtractor[Career Entity Extraction & Alias Resolver]
        ConvManager[Conversation & Context Manager]
        VoiceService[Voice Service: SpeechRecognition & pyttsx3]
        KB[(Career Knowledge Base: 25+ Rich JSON Profiles)]
        DB[(SQLite Database: Sessions, History, Checklists)]
    end

    User -->|Voice| WebSpeech
    User -->|Text| Views
    WebSpeech --> UIState
    Views -->|REST API| Router
    Router --> NLPEngine
    Router --> EntityExtractor
    NLPEngine --> ConvManager
    EntityExtractor --> ConvManager
    ConvManager <--> DB
    ConvManager <--> KB
    ConvManager --> Router
    Router -->|JSON + Audio Payload| UIState
    UIState -->|Speech Synthesis| User
```

---

## 📂 Project Structure

```text
AI-Voice-Career-Counselor/
├── backend/
│   ├── app/
│   │   ├── main.py                     # FastAPI application entrypoint and middleware
│   │   ├── api/
│   │   │   └── routes.py               # REST endpoints for chat, careers, roadmaps, lab
│   │   ├── core/
│   │   │   ├── config.py               # Configuration, paths, CORS origins
│   │   │   └── nlp.py                  # Backward-compatible NLP re-exports
│   │   ├── data/
│   │   │   ├── careers.json            # 25 rich career profiles with full metadata
│   │   │   └── interview_questions.json# Curated technical and HR questions database
│   │   ├── database/
│   │   │   └── db.py                   # SQLite connection, migrations, and repositories
│   │   ├── schemas/
│   │   │   └── models.py               # Pydantic v2 data models and request schemas
│   │   └── services/
│   │       ├── career_service.py       # Knowledge retrieval and catalog search
│   │       ├── career_extractor.py     # Entity extraction and alias resolution
│   │       ├── conversation_service.py # Core session and chat orchestration
│   │       ├── interview_engine.py     # Practice mode and answer evaluation
│   │       ├── nlp_engine.py           # Priority intent classification and skill parsing
│   │       ├── recommendation_engine.py# Multi-criteria scoring and recommendations
│   │       ├── response_engine.py      # Response formatting and markdown generator
│   │       ├── resume_engine.py        # ATS scoring and XYZ bullet generator
│   │       ├── skill_gap_engine.py     # Gap analysis and learning timeline
│   │       └── voice_service.py        # SpeechRecognition and pyttsx3 synthesis
│   └── tests/
│       ├── test_careers.py             # Knowledge base tests
│       ├── test_chat.py                # Multi-turn context tests
│       ├── test_nlp.py                 # Intent and entity accuracy tests
│       ├── test_recommendations.py     # Scoring and resume engine tests
│       └── test_voice.py               # Audio synthesis tests
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── Header.tsx              # Top bar with voice status and auto-speak toggle
│   │   │   ├── MarkdownRenderer.tsx    # Markdown processor for tables and lists
│   │   │   ├── Sidebar.tsx             # Collapsible navigation drawer
│   │   │   └── VoiceIndicator.tsx      # Waveform audio animation
│   │   ├── hooks/
│   │   │   └── useSpeech.ts            # Web Speech STT and TTS hook
│   │   ├── pages/
│   │   │   ├── CounselorPage.tsx       # Live voice & text chat counselor
│   │   │   ├── DashboardPage.tsx       # Greeting, suggestions, and quick actions
│   │   │   ├── ExplorerPage.tsx        # Searchable 25-career catalog & drawer
│   │   │   ├── InterviewPage.tsx       # Practice lab with answer grading
│   │   │   ├── RecommendationsPage.tsx # Compatibility questionnaire
│   │   │   ├── ResumePage.tsx          # ATS analyzer & bullet generator
│   │   │   ├── RoadmapsPage.tsx        # Interactive checklist & progress tracker
│   │   │   ├── SettingsPage.tsx        # Voice speeds, voice list, session manager
│   │   │   └── SkillGapPage.tsx        # Diagnostic skill gap analyzer
│   │   ├── App.tsx                     # Main layout & routing state
│   │   ├── api.ts                      # Frontend API service layer and TypeScript types
│   │   ├── main.tsx                    # React DOM entrypoint
│   │   └── styles.css                  # Tailwind styles and custom dark theme
│   ├── package.json
│   ├── tailwind.config.js
│   ├── tsconfig.json
│   └── vite.config.ts
├── docs/
│   ├── PROJECT_REPORT.md               # Complete AI & Data Science internship report
│   ├── ARCHITECTURE.md                 # In-depth architectural specification
│   └── API_DOCUMENTATION.md            # OpenAPI REST endpoint contracts
├── requirements.txt
├── .env.example
└── README.md
```

---

## 🚀 Windows PowerShell Installation & Setup

### Prerequisites

- **Python 3.12+** installed on Windows
- **Node.js v18+** & **npm** installed
- Modern Chromium browser (Chrome or Edge) for optimal Web Speech recognition

### 1. Clone & Open Directory

```powershell
cd D:\AI-Voice-Career-Counselor
```

### 2. Backend Setup

```powershell
# Create Python virtual environment if not already present
python -m venv venv

# Activate virtual environment
.\venv\Scripts\Activate.ps1

# Install required dependencies
python -m pip install -r requirements.txt

# Start FastAPI server on port 8000
python -m uvicorn backend.app.main:app --reload --host 127.0.0.1 --port 8000
```

FastAPI Swagger documentation will be available at: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

### 3. Frontend Setup (In a New PowerShell Window)

```powershell
cd D:\AI-Voice-Career-Counselor\frontend

# Install dependencies
npm install

# Start Vite development server
npm run dev
```

The web application will open at: [http://localhost:5173](http://localhost:5173)

---

## 🧪 Running Automated Tests

Run the full automated test suite using `pytest`:

```powershell
# From the project root with venv activated
& .\venv\Scripts\python.exe -m pytest backend/tests/ -v
```

All 16 test cases covering intent classification, entity extraction, multi-turn memory, career searches, recommendations, resume analysis, interview grading, and voice synthesis will execute.

To test the frontend build:

```powershell
cd frontend
npm run build
```

---

## 🌐 Supported Careers in Knowledge Base

1. **AI Engineer**
2. **Machine Learning Engineer**
3. **Data Scientist**
4. **Data Analyst**
5. **Software Engineer**
6. **Full Stack Developer**
7. **Frontend Developer**
8. **Backend Developer**
9. **Web Developer**
10. **Mobile App Developer**
11. **Android Developer**
12. **Cybersecurity Analyst**
13. **Cloud Engineer**
14. **DevOps Engineer**
15. **UI/UX Designer**
16. **Product Manager**
17. **Game Developer**
18. **Database Administrator**
19. **Network Engineer**
20. **Robotics Engineer**
21. **Computer Vision Engineer**
22. **NLP Engineer**
23. **Blockchain Developer**
24. **QA Automation Engineer**
25. **Business Analyst**

---

## 🔌 API Reference Overview

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/health` | Healthcheck and active careers count |
| `GET` | `/api/careers` | Retrieve all 25 career blueprints |
| `GET` | `/api/careers/search?q=...` | Search careers by title, skill, or tool |
| `GET` | `/api/careers/{name}` | Detailed specifications for a specific career |
| `POST` | `/api/chat` | Main conversational counselor turn (voice/text) |
| `GET` | `/api/sessions/{id}/history` | Retrieve persistent chat history for session |
| `DELETE`| `/api/sessions/{id}/history` | Wipe session history |
| `POST` | `/api/recommendations` | Multi-criteria career matching assessment |
| `POST` | `/api/skill-gap` | Diagnostic comparison of user skills vs role |
| `POST` | `/api/resume/analyze` | ATS keyword scoring and bullet generator |
| `GET` | `/api/interview/questions/{c}` | Retrieve career technical and HR questions |
| `POST` | `/api/interview/feedback` | Automated scoring & critique of user answer |
| `GET` | `/api/roadmaps/{career}` | Retrieve staged learning roadmap |
| `PUT` | `/api/sessions/{id}/roadmap/{c}`| Save user completed roadmap checklist |
| `POST` | `/api/voice/transcribe` | Server-side audio file transcription |
| `POST` | `/api/voice/synthesize` | Offline speech synthesis audio stream |

---

## 🛡️ Reliability & Security Measures

- **No Artificial Guarantees:** Salary figures are clearly labeled as approximate market guidance subject to company tier and location.
- **Safe Persistence:** SQLite uses parameterized queries throughout to prevent SQL injection.
- **Microphone Fallbacks:** Clear user guidance is provided if microphone permissions are denied or unsupported.
- **Input Validation:** Strict Pydantic v2 schemas enforce boundaries and sanitization across all REST endpoints.

---

## 🎓 Internship Task Details

- **Domain:** Artificial Intelligence & Data Science
- **Project:** AI Voice-Based Career Counselor (CareerVoice AI)
- **Tagline:** Speak Your Ambition. Discover Your Future.
- **Deliverables:** Complete production-grade web application, rule-based NLP pipeline, multi-turn memory manager, 25-career knowledge base, voice STT/TTS engine, automated pytest test suite, and project report.

---

## 📄 License

This project is licensed under the MIT License.

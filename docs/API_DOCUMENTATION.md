# CareerVoice AI — REST API Documentation

Base URL: `http://127.0.0.1:8000`

---

## 1. System Health & Metadata

### `GET /health`
Returns the status of the service, total registered careers, and API version.

**Response:**
```json
{
  "status": "ok",
  "service": "CareerVoice AI",
  "tagline": "Speak Your Ambition. Discover Your Future.",
  "careers": 25,
  "careers_count": 25,
  "version": "1.0.0"
}
```

---

## 2. Conversational Counselor

### `POST /api/chat`
Submits a voice transcript or text query to the counselor.

**Request Payload:**
```json
{
  "session_id": "session-12345",
  "message": "What skills do I need to become an AI Engineer?",
  "voice_enabled": true
}
```

**Response Payload:**
```json
{
  "session_id": "session-12345",
  "message": "### 🛠️ Required Skills for AI Engineer\n\n#### 1. Core Technical Stack\nPython, PyTorch, TensorFlow, Generative AI, LangChain, Vector Databases, MLOps, Transformers\n\n...",
  "speech_text": "To become an AI Engineer, your primary focus should be Python, PyTorch, TensorFlow, along with tools like Docker and Hugging Face.",
  "intent": "skills",
  "career": "AI Engineer",
  "related_careers": [
    "Machine Learning Engineer",
    "Data Scientist",
    "NLP Engineer",
    "Computer Vision Engineer"
  ],
  "timestamp": "2026-11-29T08:00:00Z"
}
```

### `GET /api/chat/history/{session_id}`
Retrieves persistent conversation transcripts for an active session.

**Response:**
```json
{
  "session_id": "session-12345",
  "messages": [
    {
      "id": 1,
      "role": "user",
      "content": "What skills do I need to become an AI Engineer?",
      "speech_text": null,
      "intent": null,
      "career": null,
      "created_at": "2026-11-29 08:00:00"
    },
    {
      "id": 2,
      "role": "assistant",
      "content": "### 🛠️ Required Skills for AI Engineer...",
      "speech_text": "To become an AI Engineer, your primary focus should be...",
      "intent": "skills",
      "career": "AI Engineer",
      "created_at": "2026-11-29 08:00:01"
    }
  ]
}
```

### `DELETE /api/chat/history/{session_id}`
Clears conversation history and resets session context.

---

## 3. Career Knowledge Catalog

### `GET /api/careers`
Returns all 25 structured career specifications.

### `GET /api/careers/search?q={query}&category={category}`
Filters careers dynamically.

**Sample Request:**
`GET /api/careers/search?q=python&category=Artificial%20Intelligence%20%26%20Data`

### `GET /api/careers/{career_identifier}`
Fetches full blueprints by name or slug (e.g. `ai-engineer` or `AI Engineer`).

---

## 4. Roadmaps & Progress Tracking

### `GET /api/roadmaps/{career_name}?level={level}`
Retrieves staged learning milestones.

**Response:**
```json
{
  "career": "AI Engineer",
  "category": "Artificial Intelligence & Data",
  "level": "all",
  "roadmap": [
    {
      "phase": "Phase 1",
      "level": "Beginner",
      "title": "Programming & Math Foundations",
      "description": "Master Python, OOP, Linear Algebra, and Multivariable Calculus.",
      "duration": "6-8 Weeks"
    },
    {
      "phase": "Phase 2",
      "level": "Beginner",
      "title": "Data Manipulation & Exploratory Analysis",
      "description": "Work with NumPy, Pandas, Matplotlib, and clean real-world noisy datasets.",
      "duration": "4-6 Weeks"
    }
  ]
}
```

### `PUT /api/sessions/{session_id}/roadmap/{career_name}`
Updates user checklist completion.

**Request:**
```json
{
  "completed_steps": [
    "Phase 1-Programming & Math Foundations"
  ]
}
```

---

## 5. Diagnostic & Assessment Endpoints

### `POST /api/recommendations`
Evaluates user skills and interests.

**Request:**
```json
{
  "skills": ["Python", "SQL", "Pandas"],
  "interests": ["Artificial Intelligence", "Data & Analytics"],
  "education": "B.Tech Computer Science",
  "work_style": "analytical",
  "career_goals": "Land first tech internship",
  "experience_level": "Beginner"
}
```

**Response:**
```json
{
  "recommendations": [
    {
      "career": "Data Scientist",
      "score": 85,
      "category": "Artificial Intelligence & Data",
      "description": "Combines domain expertise, advanced statistical analysis, and machine learning...",
      "salary": "₹7 LPA – ₹32 LPA",
      "why_it_fits": [
        "Your background in Python, Sql directly applies to this role.",
        "Your passion for Data & Analytics aligns with day-to-day responsibilities."
      ],
      "matching_skills": ["Python", "SQL"],
      "skills_to_develop": ["Statistics", "Machine Learning", "Data Visualization"],
      "recommended_starting_point": "Start with Python and complete a hands-on project to build early momentum.",
      "suggested_project": {
        "title": "Exploratory Sales Analysis",
        "description": "Identify seasonal purchase trends and customer cohorts using a retail dataset."
      }
    }
  ]
}
```

### `POST /api/skill-gap`
Analyzes missing skills and prescribes an actionable curriculum.

**Request:**
```json
{
  "career": "AI Engineer",
  "skills": ["Python", "HTML", "Java"]
}
```

**Response:**
```json
{
  "career": "AI Engineer",
  "match_percentage": 25,
  "possessed_skills": ["Python"],
  "missing_skills": [
    {
      "skill": "Linear Algebra & Statistics",
      "priority": "High",
      "stage": "Phase 1 - Fundamentals"
    },
    {
      "skill": "PyTorch",
      "priority": "High",
      "stage": "Phase 2 - Core Competency"
    }
  ],
  "suggested_learning_plan": [
    {
      "step": "Step 1: Bridge Foundational Gap",
      "focus": "Linear Algebra & Statistics, Data Structures, NumPy & Pandas",
      "duration": "4-6 Weeks",
      "goal": "Build baseline fluency and complete 1 guided introductory project."
    }
  ],
  "estimated_timeline": "4 to 6 Months of disciplined fundamentals and progressive project building"
}
```

### `POST /api/resume/analyze`
Scores ATS readiness and generates tailored accomplishment statements.

**Request:**
```json
{
  "career": "Software Engineer",
  "resume_text": "Built Python and SQL backend services with unit tests and Docker deployment.",
  "education": "B.Tech Computer Science",
  "skills": ["Python", "SQL", "Docker", "Git"]
}
```

**Response:**
```json
{
  "career": "Software Engineer",
  "ats_score": 78,
  "summary": "Your profile demonstrates strong alignment with 4 core Software Engineer keywords.",
  "matched_skills": ["Docker", "Git", "Python", "SQL"],
  "missing_keywords": ["C++", "Java", "System Design"],
  "action_verbs_recommended": ["Architected", "Orchestrated", "Implemented", "Optimized"],
  "tailored_bullet_points": [
    "Architected and deployed a production-grade Software Engineer solution utilizing Docker, Git, Python, reducing processing latency by 28%.",
    "Engineered scalable, thoroughly tested modules following clean architecture principles, maintaining 90%+ automated test coverage."
  ],
  "ats_guidance": "Applicant Tracking Systems scan for exact keyword matches..."
}
```

### `GET /api/interview/questions/{career_name}`
Returns curated technical and behavioral questions.

### `POST /api/interview/feedback`
Grades candidate answer submission.

**Request:**
```json
{
  "career": "Frontend Developer",
  "question": "How does React Virtual DOM work?",
  "user_answer": "React maintains an in-memory representation of the DOM. When state changes, it generates a new virtual DOM tree and diffs it using reconciliation, updating only changed elements in the real DOM."
}
```

**Response:**
```json
{
  "score": 85,
  "strengths": [
    "Clear and direct response.",
    "Effective communication structure highlighting technical mechanisms (when, reconciliation)."
  ],
  "areas_for_improvement": [],
  "critique": "Strong, polished interview response! You demonstrated technical competence and structured articulation.",
  "sample_answer": "React maintains an in-memory lightweight representation...",
  "tips": "Explain why stable key props are necessary for list rendering performance."
}
```

---

## 6. Voice Audio Endpoints

### `POST /api/voice/transcribe`
Accepts a multipart `audio_file` (WAV/WebM) and transcribes using server-side SpeechRecognition.

### `POST /api/voice/synthesize`
Generates base64-encoded audio (WAV) using `pyttsx3` or `gTTS`.

**Request:**
```json
{
  "text": "Hello, welcome to CareerVoice AI.",
  "rate": 180,
  "engine": "pyttsx3"
}
```

**Response:**
```json
{
  "success": true,
  "audio_base64": "UklGRiS9... (base64 string)",
  "format": "audio/wav",
  "error": null
}
```

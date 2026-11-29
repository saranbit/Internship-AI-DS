# CareerVoice AI — Architectural Specification

## 1. High-Level Architecture Overview

CareerVoice AI is designed with clean architectural separation between presentation, application logic, and persistence layers.

```mermaid
flowchart TD
    Client["React 18 + Vite + TypeScript Frontend"]
    
    subgraph REST_API["FastAPI Application"]
        Main["FastAPI App (app/main.py)"]
        Routes["API Router (app/api/routes.py)"]
        
        subgraph Services["Core Application Services"]
            ConvService["Conversation Service"]
            NLPEngine["NLP Intent Engine"]
            EntityExtractor["Career Extractor"]
            ResponseEngine["Response Generator"]
            RecEngine["Recommendation Engine"]
            SkillGapEngine["Skill Gap Engine"]
            ResumeEngine["Resume Engine"]
            InterviewEngine["Interview Engine"]
            VoiceService["Voice Service"]
        end
        
        subgraph Persistence["Storage & Data"]
            SQLite[("SQLite DB (career_counselor.db)")]
            KB[("Career Knowledge Base (careers.json)")]
            Interviews[("Interview DB (interview_questions.json)")]
        end
    end
    
    Client <-->|HTTP/REST & Web Speech API| Routes
    Routes --> Services
    Services <--> Persistence
```

---

## 2. Storage & Database Schema

The database runs on SQLite configured in **Write-Ahead Logging (WAL)** mode with a 20-second timeout to maximize concurrent read/write throughput without table deadlocks.

### Database Tables

#### `sessions`
Stores active session context, last mentioned career, user goals, and detected skills.
```sql
CREATE TABLE IF NOT EXISTS sessions (
    id TEXT PRIMARY KEY,
    last_career TEXT,
    last_intent TEXT,
    target_career TEXT,
    known_skills TEXT DEFAULT '[]',
    goal TEXT DEFAULT '',
    created_at TEXT DEFAULT CURRENT_TIMESTAMP,
    updated_at TEXT DEFAULT CURRENT_TIMESTAMP
);
```

#### `messages`
Stores multi-turn chat transcripts, roles, intents, and audio synthesis text.
```sql
CREATE TABLE IF NOT EXISTS messages (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    session_id TEXT NOT NULL,
    role TEXT NOT NULL,
    content TEXT NOT NULL,
    speech_text TEXT,
    intent TEXT,
    career TEXT,
    created_at TEXT DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY(session_id) REFERENCES sessions(id) ON DELETE CASCADE
);
CREATE INDEX IF NOT EXISTS idx_messages_session ON messages(session_id);
```

#### `preferences`
Stores user profile, current skills, interests, and frontend voice/theme preferences.
```sql
CREATE TABLE IF NOT EXISTS preferences (
    session_id TEXT PRIMARY KEY,
    interests TEXT DEFAULT '[]',
    current_skills TEXT DEFAULT '[]',
    education TEXT DEFAULT '',
    preferred_career TEXT DEFAULT '',
    settings TEXT DEFAULT '{}',
    updated_at TEXT DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY(session_id) REFERENCES sessions(id) ON DELETE CASCADE
);
```

#### `roadmap_progress`
Tracks user checklist checkboxes for each specific career.
```sql
CREATE TABLE IF NOT EXISTS roadmap_progress (
    session_id TEXT NOT NULL,
    career TEXT NOT NULL,
    completed_steps TEXT DEFAULT '[]',
    updated_at TEXT DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY(session_id, career),
    FOREIGN KEY(session_id) REFERENCES sessions(id) ON DELETE CASCADE
);
```

---

## 3. Voice Interaction Pipeline

CareerVoice AI utilizes a hybrid client-server voice processing pipeline:

```mermaid
sequenceDiagram
    participant User
    participant Browser as Browser Client
    participant WebSpeech as Web Speech API
    participant Server as FastAPI Server
    participant VoiceEngine as pyttsx3 / SpeechRecognition

    User->>Browser: Clicks Microphone Button
    Browser->>WebSpeech: start() [Recognition]
    User->>Browser: Speaks "What skills do I need for AI Engineering?"
    WebSpeech-->>Browser: Interim & Final Transcripts
    Browser->>Server: POST /api/chat { message: "...", session_id: "..." }
    Server-->>Browser: JSON { message, speech_text, intent, career }
    
    alt Browser Speech Synthesis Enabled
        Browser->>WebSpeech: speak(speech_text)
        WebSpeech-->>User: Natural Audio Output
    else Server-Side Offline Audio Fallback
        Browser->>Server: POST /api/voice/synthesize { text: speech_text }
        Server->>VoiceEngine: pyttsx3.save_to_file()
        Server-->>Browser: Base64 WAV Stream
        Browser-->>User: HTML5 Audio Playback
    end
```

---

## 4. Frontend Component Hierarchy

```text
App.tsx
├── Sidebar (Collapsible, Session ID, Navigation tabs)
├── Header (Active Tab title, VoiceIndicator, Auto-Speak toggle, Clear chat)
└── Main Content Container
    ├── DashboardPage (Hero, Voice quick-trigger, Prompt cards, Module shortcuts)
    ├── CounselorPage (Chat messages, MarkdownRenderer, Speech-to-Text input, Audio controls)
    ├── ExplorerPage (Search bar, Category tabs, Career Cards, Detail Slide-over modal)
    ├── RoadmapsPage (Career selector, Level filter, Milestone checklist, Progress bar)
    ├── RecommendationsPage (Questionnaire, Matching engine, Top 3 compatibility cards)
    ├── SkillGapPage (Target career, Possessed vs Missing breakdown, Learning curriculum)
    ├── ResumePage (ATS score gauge, Google XYZ bullet generator, Summary suggestions)
    ├── InterviewPage (Question list, Voice answer recording, Instant scoring & critique)
    └── SettingsPage (Voice selector, Speech rate slider, Session switcher, Database purge)
```

---

## 5. Security & Reliability Considerations

1. **Parameter Sanitization:** All SQLite queries execute through parameterized inputs (`?`), preventing SQL injection.
2. **CORS Enforcement:** FastAPI restricts allowable origins via configurable environment lists (`http://localhost:5173`, `http://127.0.0.1:5173`, etc.).
3. **Data Privacy:** All session transcripts, resume texts, and interview answers remain in local SQLite files without leaking to third-party tracking APIs.
4. **Resilient Microphone Handling:** In the event that a user denies microphone permissions or lacks an audio input hardware device, the system surfaces clear guidance and allows uninterrupted text interaction.

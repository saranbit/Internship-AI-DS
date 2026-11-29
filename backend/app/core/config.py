import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = Path(__file__).resolve().parents[3]
DATA_DIR = BASE_DIR / "backend" / "app" / "data"
CAREERS_FILE = DATA_DIR / "careers.json"
INTERVIEWS_FILE = DATA_DIR / "interview_questions.json"

DB_DIR = BASE_DIR / "data"
DB_DIR.mkdir(parents=True, exist_ok=True)
DB_PATH = os.getenv("DATABASE_PATH", str(DB_DIR / "career_counselor.db"))

default_origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
    "http://localhost:3000",
    "http://127.0.0.1:3000",
    "http://localhost:8000",
    "http://127.0.0.1:8000",
    "https://careervoice-ai.netlify.app",
]
env_origins = [item.strip() for item in os.getenv("CORS_ORIGINS", "").split(",") if item.strip()]
CORS_ORIGINS = list(set(default_origins + env_origins))

APP_NAME = os.getenv("APP_NAME", "CareerVoice AI")
APP_TAGLINE = "Speak Your Ambition. Discover Your Future."
VERSION = "1.0.0"

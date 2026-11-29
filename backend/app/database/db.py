import sqlite3
import json
from contextlib import contextmanager
from pathlib import Path
from typing import List, Dict, Any, Optional
from backend.app.core.config import DB_PATH

DB_FILE = Path(DB_PATH)


def get_db_path() -> Path:
    return DB_FILE


def initialize_database(db_path: Optional[str] = None):
    path = Path(db_path or DB_PATH)
    path.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(path) as connection:
        connection.executescript("""
        CREATE TABLE IF NOT EXISTS users (
            id TEXT PRIMARY KEY,
            email TEXT UNIQUE,
            password_hash TEXT,
            name TEXT NOT NULL,
            is_guest INTEGER DEFAULT 0,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS sessions (
            id TEXT PRIMARY KEY,
            user_id TEXT,
            last_career TEXT,
            last_intent TEXT,
            target_career TEXT,
            known_skills TEXT DEFAULT '[]',
            goal TEXT DEFAULT '',
            created_at TEXT DEFAULT CURRENT_TIMESTAMP,
            updated_at TEXT DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY(user_id) REFERENCES users(id) ON DELETE SET NULL
        );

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

        CREATE TABLE IF NOT EXISTS roadmap_progress (
            session_id TEXT NOT NULL,
            career TEXT NOT NULL,
            completed_steps TEXT DEFAULT '[]',
            updated_at TEXT DEFAULT CURRENT_TIMESTAMP,
            PRIMARY KEY(session_id, career),
            FOREIGN KEY(session_id) REFERENCES sessions(id) ON DELETE CASCADE
        );

        CREATE INDEX IF NOT EXISTS idx_messages_session ON messages(session_id);
        """)

        # Migration: ensure newly added columns exist in existing databases
        cursor = connection.cursor()
        cursor.execute("PRAGMA table_info(sessions)")
        existing_cols = {col[1] for col in cursor.fetchall()}
        if "target_career" not in existing_cols:
            cursor.execute("ALTER TABLE sessions ADD COLUMN target_career TEXT")
        if "known_skills" not in existing_cols:
            cursor.execute("ALTER TABLE sessions ADD COLUMN known_skills TEXT DEFAULT '[]'")
        if "goal" not in existing_cols:
            cursor.execute("ALTER TABLE sessions ADD COLUMN goal TEXT DEFAULT ''")
        if "user_id" not in existing_cols:
            cursor.execute("ALTER TABLE sessions ADD COLUMN user_id TEXT")

        cursor.execute("PRAGMA table_info(messages)")
        msg_cols = {col[1] for col in cursor.fetchall()}
        if "speech_text" not in msg_cols:
            cursor.execute("ALTER TABLE messages ADD COLUMN speech_text TEXT")

        connection.commit()


@contextmanager
def database_connection(db_path: Optional[str] = None):
    initialize_database(db_path)
    connection = sqlite3.connect(db_path or DB_PATH, timeout=20.0)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA journal_mode=WAL;")
    try:
        yield connection
    finally:
        connection.close()


def ensure_session(connection: sqlite3.Connection, session_id: str):
    connection.execute("INSERT OR IGNORE INTO sessions(id) VALUES (?)", (session_id,))


def get_session_context(session_id: str, conn: Optional[sqlite3.Connection] = None) -> Dict[str, Any]:
    if conn is not None:
        ensure_session(conn, session_id)
        row = conn.execute(
            "SELECT last_career, last_intent, target_career, known_skills, goal FROM sessions WHERE id=?",
            (session_id,)
        ).fetchone()
        if not row:
            return {"last_career": None, "last_intent": None, "target_career": None, "known_skills": [], "goal": ""}
        data = dict(row)
        try:
            data["known_skills"] = json.loads(data["known_skills"] or "[]")
        except Exception:
            data["known_skills"] = []
        return data

    with database_connection() as c:
        return get_session_context(session_id, conn=c)


def update_session_context(
    session_id: str,
    last_career: Optional[str] = None,
    last_intent: Optional[str] = None,
    target_career: Optional[str] = None,
    add_skills: Optional[List[str]] = None,
    goal: Optional[str] = None,
    conn: Optional[sqlite3.Connection] = None
):
    if conn is not None:
        ensure_session(conn, session_id)
        ctx = get_session_context(session_id, conn=conn)
        career_to_save = last_career if last_career is not None else ctx.get("last_career")
        intent_to_save = last_intent if last_intent is not None else ctx.get("last_intent")
        target_to_save = target_career if target_career is not None else ctx.get("target_career")
        goal_to_save = goal if goal is not None else ctx.get("goal")

        existing_skills = set(ctx.get("known_skills", []))
        if add_skills:
            for s in add_skills:
                if s and len(s.strip()) > 1:
                    existing_skills.add(s.strip().title())

        skills_json = json.dumps(sorted(list(existing_skills)))

        conn.execute(
            """
            UPDATE sessions 
            SET last_career=?, last_intent=?, target_career=?, known_skills=?, goal=?, updated_at=CURRENT_TIMESTAMP
            WHERE id=?
            """,
            (career_to_save, intent_to_save, target_to_save, skills_json, goal_to_save, session_id)
        )
        conn.commit()


# ---------------------------------------------------------------------------
# Multi-User Authentication & Isolation
# ---------------------------------------------------------------------------
import hashlib
import secrets
import uuid


def hash_password(password: str, salt: Optional[str] = None) -> str:
    if not salt:
        salt = secrets.token_hex(16)
    hashed = hashlib.sha256((salt + password).encode("utf-8")).hexdigest()
    return f"{salt}${hashed}"


def verify_password(password: str, stored_hash: str) -> bool:
    try:
        salt, expected_hash = stored_hash.split("$", 1)
        actual_hash = hashlib.sha256((salt + password).encode("utf-8")).hexdigest()
        return actual_hash == expected_hash
    except Exception:
        return False


def create_user(name: str, email: Optional[str] = None, password: Optional[str] = None, is_guest: bool = False) -> Dict[str, Any]:
    user_id = str(uuid.uuid4())
    pw_hash = hash_password(password) if password else None
    with database_connection() as conn:
        conn.execute(
            "INSERT INTO users (id, email, password_hash, name, is_guest) VALUES (?, ?, ?, ?, ?)",
            (user_id, email.lower() if email else None, pw_hash, name, 1 if is_guest else 0)
        )
        conn.commit()
    return {"id": user_id, "name": name, "email": email, "is_guest": is_guest}


def authenticate_user(email: str, password: str) -> Optional[Dict[str, Any]]:
    with database_connection() as conn:
        row = conn.execute(
            "SELECT id, email, password_hash, name, is_guest FROM users WHERE email=?",
            (email.lower().strip(),)
        ).fetchone()
        if not row or not row["password_hash"]:
            return None
        if verify_password(password, row["password_hash"]):
            return {"id": row["id"], "email": row["email"], "name": row["name"], "is_guest": bool(row["is_guest"])}
    return None


def get_user_by_id(user_id: str) -> Optional[Dict[str, Any]]:
    with database_connection() as conn:
        row = conn.execute(
            "SELECT id, email, name, is_guest, created_at FROM users WHERE id=?",
            (user_id,)
        ).fetchone()
        if not row:
            return None
        return {
            "id": row["id"],
            "email": row["email"],
            "name": row["name"],
            "is_guest": bool(row["is_guest"]),
            "created_at": row["created_at"]
        }


def create_guest_user() -> Dict[str, Any]:
    guest_num = secrets.randbelow(9000) + 1000
    guest_name = f"Guest Explorer #{guest_num}"
    return create_user(name=guest_name, is_guest=True)


def link_session_to_user(session_id: str, user_id: str):
    with database_connection() as conn:
        ensure_session(conn, session_id)
        conn.execute("UPDATE sessions SET user_id=? WHERE id=?", (user_id, session_id))
        conn.commit()


def get_user_sessions(user_id: str) -> List[Dict[str, Any]]:
    with database_connection() as conn:
        rows = conn.execute(
            "SELECT id, last_career, last_intent, target_career, updated_at FROM sessions WHERE user_id=? ORDER BY updated_at DESC",
            (user_id,)
        ).fetchall()
        return [dict(r) for r in rows]
        return

    with database_connection() as c:
        update_session_context(session_id, last_career, last_intent, target_career, add_skills, goal, conn=c)


def save_message(
    session_id: str,
    role: str,
    content: str,
    speech_text: Optional[str] = None,
    intent: Optional[str] = None,
    career: Optional[str] = None
) -> int:
    with database_connection() as conn:
        ensure_session(conn, session_id)
        cursor = conn.execute(
            """
            INSERT INTO messages(session_id, role, content, speech_text, intent, career)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (session_id, role, content, speech_text, intent, career)
        )
        msg_id = cursor.lastrowid
        conn.commit()


# ---------------------------------------------------------------------------
# Multi-User Authentication & Isolation
# ---------------------------------------------------------------------------
import hashlib
import secrets
import uuid


def hash_password(password: str, salt: Optional[str] = None) -> str:
    if not salt:
        salt = secrets.token_hex(16)
    hashed = hashlib.sha256((salt + password).encode("utf-8")).hexdigest()
    return f"{salt}${hashed}"


def verify_password(password: str, stored_hash: str) -> bool:
    try:
        salt, expected_hash = stored_hash.split("$", 1)
        actual_hash = hashlib.sha256((salt + password).encode("utf-8")).hexdigest()
        return actual_hash == expected_hash
    except Exception:
        return False


def create_user(name: str, email: Optional[str] = None, password: Optional[str] = None, is_guest: bool = False) -> Dict[str, Any]:
    user_id = str(uuid.uuid4())
    pw_hash = hash_password(password) if password else None
    with database_connection() as conn:
        conn.execute(
            "INSERT INTO users (id, email, password_hash, name, is_guest) VALUES (?, ?, ?, ?, ?)",
            (user_id, email.lower() if email else None, pw_hash, name, 1 if is_guest else 0)
        )
        conn.commit()
    return {"id": user_id, "name": name, "email": email, "is_guest": is_guest}


def authenticate_user(email: str, password: str) -> Optional[Dict[str, Any]]:
    with database_connection() as conn:
        row = conn.execute(
            "SELECT id, email, password_hash, name, is_guest FROM users WHERE email=?",
            (email.lower().strip(),)
        ).fetchone()
        if not row or not row["password_hash"]:
            return None
        if verify_password(password, row["password_hash"]):
            return {"id": row["id"], "email": row["email"], "name": row["name"], "is_guest": bool(row["is_guest"])}
    return None


def get_user_by_id(user_id: str) -> Optional[Dict[str, Any]]:
    with database_connection() as conn:
        row = conn.execute(
            "SELECT id, email, name, is_guest, created_at FROM users WHERE id=?",
            (user_id,)
        ).fetchone()
        if not row:
            return None
        return {
            "id": row["id"],
            "email": row["email"],
            "name": row["name"],
            "is_guest": bool(row["is_guest"]),
            "created_at": row["created_at"]
        }


def create_guest_user() -> Dict[str, Any]:
    guest_num = secrets.randbelow(9000) + 1000
    guest_name = f"Guest Explorer #{guest_num}"
    return create_user(name=guest_name, is_guest=True)


def link_session_to_user(session_id: str, user_id: str):
    with database_connection() as conn:
        ensure_session(conn, session_id)
        conn.execute("UPDATE sessions SET user_id=? WHERE id=?", (user_id, session_id))
        conn.commit()


def get_user_sessions(user_id: str) -> List[Dict[str, Any]]:
    with database_connection() as conn:
        rows = conn.execute(
            "SELECT id, last_career, last_intent, target_career, updated_at FROM sessions WHERE user_id=? ORDER BY updated_at DESC",
            (user_id,)
        ).fetchall()
        return [dict(r) for r in rows]
        return msg_id


def get_conversation_history(session_id: str, limit: int = 50) -> List[Dict[str, Any]]:
    with database_connection() as conn:
        ensure_session(conn, session_id)
        rows = conn.execute(
            """
            SELECT id, role, content, speech_text, intent, career, created_at
            FROM messages
            WHERE session_id=?
            ORDER BY id ASC
            LIMIT ?
            """,
            (session_id, limit)
        ).fetchall()
        return [dict(r) for r in rows]


def clear_conversation_history(session_id: str):
    with database_connection() as conn:
        conn.execute("DELETE FROM messages WHERE session_id=?", (session_id,))
        conn.execute(
            "UPDATE sessions SET last_career=NULL, last_intent=NULL, target_career=NULL, known_skills='[]', goal='' WHERE id=?",
            (session_id,)
        )
        conn.commit()


# ---------------------------------------------------------------------------
# Multi-User Authentication & Isolation
# ---------------------------------------------------------------------------
import hashlib
import secrets
import uuid


def hash_password(password: str, salt: Optional[str] = None) -> str:
    if not salt:
        salt = secrets.token_hex(16)
    hashed = hashlib.sha256((salt + password).encode("utf-8")).hexdigest()
    return f"{salt}${hashed}"


def verify_password(password: str, stored_hash: str) -> bool:
    try:
        salt, expected_hash = stored_hash.split("$", 1)
        actual_hash = hashlib.sha256((salt + password).encode("utf-8")).hexdigest()
        return actual_hash == expected_hash
    except Exception:
        return False


def create_user(name: str, email: Optional[str] = None, password: Optional[str] = None, is_guest: bool = False) -> Dict[str, Any]:
    user_id = str(uuid.uuid4())
    pw_hash = hash_password(password) if password else None
    with database_connection() as conn:
        conn.execute(
            "INSERT INTO users (id, email, password_hash, name, is_guest) VALUES (?, ?, ?, ?, ?)",
            (user_id, email.lower() if email else None, pw_hash, name, 1 if is_guest else 0)
        )
        conn.commit()
    return {"id": user_id, "name": name, "email": email, "is_guest": is_guest}


def authenticate_user(email: str, password: str) -> Optional[Dict[str, Any]]:
    with database_connection() as conn:
        row = conn.execute(
            "SELECT id, email, password_hash, name, is_guest FROM users WHERE email=?",
            (email.lower().strip(),)
        ).fetchone()
        if not row or not row["password_hash"]:
            return None
        if verify_password(password, row["password_hash"]):
            return {"id": row["id"], "email": row["email"], "name": row["name"], "is_guest": bool(row["is_guest"])}
    return None


def get_user_by_id(user_id: str) -> Optional[Dict[str, Any]]:
    with database_connection() as conn:
        row = conn.execute(
            "SELECT id, email, name, is_guest, created_at FROM users WHERE id=?",
            (user_id,)
        ).fetchone()
        if not row:
            return None
        return {
            "id": row["id"],
            "email": row["email"],
            "name": row["name"],
            "is_guest": bool(row["is_guest"]),
            "created_at": row["created_at"]
        }


def create_guest_user() -> Dict[str, Any]:
    guest_num = secrets.randbelow(9000) + 1000
    guest_name = f"Guest Explorer #{guest_num}"
    return create_user(name=guest_name, is_guest=True)


def link_session_to_user(session_id: str, user_id: str):
    with database_connection() as conn:
        ensure_session(conn, session_id)
        conn.execute("UPDATE sessions SET user_id=? WHERE id=?", (user_id, session_id))
        conn.commit()


def get_user_sessions(user_id: str) -> List[Dict[str, Any]]:
    with database_connection() as conn:
        rows = conn.execute(
            "SELECT id, last_career, last_intent, target_career, updated_at FROM sessions WHERE user_id=? ORDER BY updated_at DESC",
            (user_id,)
        ).fetchall()
        return [dict(r) for r in rows]


def get_user_preferences(session_id: str, conn: Optional[sqlite3.Connection] = None) -> Dict[str, Any]:
    if conn is not None:
        ensure_session(conn, session_id)
        row = conn.execute("SELECT * FROM preferences WHERE session_id=?", (session_id,)).fetchone()
        if not row:
            default_prefs = {
                "session_id": session_id,
                "interests": [],
                "current_skills": [],
                "education": "",
                "preferred_career": "",
                "settings": {"auto_speak": False, "speech_rate": 1.0, "voice": "default", "theme": "dark"}
            }
            return default_prefs
        d = dict(row)
        try:
            d["interests"] = json.loads(d["interests"] or "[]")
        except Exception:
            d["interests"] = []
        try:
            d["current_skills"] = json.loads(d["current_skills"] or "[]")
        except Exception:
            d["current_skills"] = []
        try:
            d["settings"] = json.loads(d["settings"] or "{}")
        except Exception:
            d["settings"] = {}
        return d

    with database_connection() as c:
        return get_user_preferences(session_id, conn=c)


def save_user_preferences(
    session_id: str,
    interests: List[str],
    current_skills: List[str],
    education: str = "",
    preferred_career: str = "",
    settings: Optional[Dict[str, Any]] = None,
    conn: Optional[sqlite3.Connection] = None
):
    if conn is not None:
        ensure_session(conn, session_id)
        existing = get_user_preferences(session_id, conn=conn)
        merged_settings = existing.get("settings", {})
        if settings:
            merged_settings.update(settings)

        conn.execute(
            """
            INSERT INTO preferences (session_id, interests, current_skills, education, preferred_career, settings, updated_at)
            VALUES (?, ?, ?, ?, ?, ?, CURRENT_TIMESTAMP)
            ON CONFLICT(session_id) DO UPDATE SET
                interests=excluded.interests,
                current_skills=excluded.current_skills,
                education=excluded.education,
                preferred_career=excluded.preferred_career,
                settings=excluded.settings,
                updated_at=CURRENT_TIMESTAMP
            """,
            (
                session_id,
                json.dumps(interests),
                json.dumps(current_skills),
                education,
                preferred_career,
                json.dumps(merged_settings)
            )
        )
        conn.commit()


# ---------------------------------------------------------------------------
# Multi-User Authentication & Isolation
# ---------------------------------------------------------------------------
import hashlib
import secrets
import uuid


def hash_password(password: str, salt: Optional[str] = None) -> str:
    if not salt:
        salt = secrets.token_hex(16)
    hashed = hashlib.sha256((salt + password).encode("utf-8")).hexdigest()
    return f"{salt}${hashed}"


def verify_password(password: str, stored_hash: str) -> bool:
    try:
        salt, expected_hash = stored_hash.split("$", 1)
        actual_hash = hashlib.sha256((salt + password).encode("utf-8")).hexdigest()
        return actual_hash == expected_hash
    except Exception:
        return False


def create_user(name: str, email: Optional[str] = None, password: Optional[str] = None, is_guest: bool = False) -> Dict[str, Any]:
    user_id = str(uuid.uuid4())
    pw_hash = hash_password(password) if password else None
    with database_connection() as conn:
        conn.execute(
            "INSERT INTO users (id, email, password_hash, name, is_guest) VALUES (?, ?, ?, ?, ?)",
            (user_id, email.lower() if email else None, pw_hash, name, 1 if is_guest else 0)
        )
        conn.commit()
    return {"id": user_id, "name": name, "email": email, "is_guest": is_guest}


def authenticate_user(email: str, password: str) -> Optional[Dict[str, Any]]:
    with database_connection() as conn:
        row = conn.execute(
            "SELECT id, email, password_hash, name, is_guest FROM users WHERE email=?",
            (email.lower().strip(),)
        ).fetchone()
        if not row or not row["password_hash"]:
            return None
        if verify_password(password, row["password_hash"]):
            return {"id": row["id"], "email": row["email"], "name": row["name"], "is_guest": bool(row["is_guest"])}
    return None


def get_user_by_id(user_id: str) -> Optional[Dict[str, Any]]:
    with database_connection() as conn:
        row = conn.execute(
            "SELECT id, email, name, is_guest, created_at FROM users WHERE id=?",
            (user_id,)
        ).fetchone()
        if not row:
            return None
        return {
            "id": row["id"],
            "email": row["email"],
            "name": row["name"],
            "is_guest": bool(row["is_guest"]),
            "created_at": row["created_at"]
        }


def create_guest_user() -> Dict[str, Any]:
    guest_num = secrets.randbelow(9000) + 1000
    guest_name = f"Guest Explorer #{guest_num}"
    return create_user(name=guest_name, is_guest=True)


def link_session_to_user(session_id: str, user_id: str):
    with database_connection() as conn:
        ensure_session(conn, session_id)
        conn.execute("UPDATE sessions SET user_id=? WHERE id=?", (user_id, session_id))
        conn.commit()


def get_user_sessions(user_id: str) -> List[Dict[str, Any]]:
    with database_connection() as conn:
        rows = conn.execute(
            "SELECT id, last_career, last_intent, target_career, updated_at FROM sessions WHERE user_id=? ORDER BY updated_at DESC",
            (user_id,)
        ).fetchall()
        return [dict(r) for r in rows]
        return

    with database_connection() as c:
        save_user_preferences(session_id, interests, current_skills, education, preferred_career, settings, conn=c)


def get_roadmap_progress_db(session_id: str, career_name: str) -> Dict[str, Any]:
    with database_connection() as conn:
        ensure_session(conn, session_id)
        row = conn.execute(
            "SELECT completed_steps FROM roadmap_progress WHERE session_id=? AND career=?",
            (session_id, career_name)
        ).fetchone()
        if not row:
            return {"session_id": session_id, "career": career_name, "completed_steps": []}
        try:
            steps = json.loads(row["completed_steps"] or "[]")
        except Exception:
            steps = []
        return {"session_id": session_id, "career": career_name, "completed_steps": steps}


def save_roadmap_progress_db(session_id: str, career_name: str, completed_steps: List[str]):
    with database_connection() as conn:
        ensure_session(conn, session_id)
        conn.execute(
            """
            INSERT INTO roadmap_progress (session_id, career, completed_steps, updated_at)
            VALUES (?, ?, ?, CURRENT_TIMESTAMP)
            ON CONFLICT(session_id, career) DO UPDATE SET
                completed_steps=excluded.completed_steps,
                updated_at=CURRENT_TIMESTAMP
            """,
            (session_id, career_name, json.dumps(completed_steps))
        )
        conn.commit()


# ---------------------------------------------------------------------------
# Multi-User Authentication & Isolation
# ---------------------------------------------------------------------------
import hashlib
import secrets
import uuid


def hash_password(password: str, salt: Optional[str] = None) -> str:
    if not salt:
        salt = secrets.token_hex(16)
    hashed = hashlib.sha256((salt + password).encode("utf-8")).hexdigest()
    return f"{salt}${hashed}"


def verify_password(password: str, stored_hash: str) -> bool:
    try:
        salt, expected_hash = stored_hash.split("$", 1)
        actual_hash = hashlib.sha256((salt + password).encode("utf-8")).hexdigest()
        return actual_hash == expected_hash
    except Exception:
        return False


def create_user(name: str, email: Optional[str] = None, password: Optional[str] = None, is_guest: bool = False) -> Dict[str, Any]:
    user_id = str(uuid.uuid4())
    pw_hash = hash_password(password) if password else None
    with database_connection() as conn:
        conn.execute(
            "INSERT INTO users (id, email, password_hash, name, is_guest) VALUES (?, ?, ?, ?, ?)",
            (user_id, email.lower() if email else None, pw_hash, name, 1 if is_guest else 0)
        )
        conn.commit()
    return {"id": user_id, "name": name, "email": email, "is_guest": is_guest}


def authenticate_user(email: str, password: str) -> Optional[Dict[str, Any]]:
    with database_connection() as conn:
        row = conn.execute(
            "SELECT id, email, password_hash, name, is_guest FROM users WHERE email=?",
            (email.lower().strip(),)
        ).fetchone()
        if not row or not row["password_hash"]:
            return None
        if verify_password(password, row["password_hash"]):
            return {"id": row["id"], "email": row["email"], "name": row["name"], "is_guest": bool(row["is_guest"])}
    return None


def get_user_by_id(user_id: str) -> Optional[Dict[str, Any]]:
    with database_connection() as conn:
        row = conn.execute(
            "SELECT id, email, name, is_guest, created_at FROM users WHERE id=?",
            (user_id,)
        ).fetchone()
        if not row:
            return None
        return {
            "id": row["id"],
            "email": row["email"],
            "name": row["name"],
            "is_guest": bool(row["is_guest"]),
            "created_at": row["created_at"]
        }


def create_guest_user() -> Dict[str, Any]:
    guest_num = secrets.randbelow(9000) + 1000
    guest_name = f"Guest Explorer #{guest_num}"
    return create_user(name=guest_name, is_guest=True)


def link_session_to_user(session_id: str, user_id: str):
    with database_connection() as conn:
        ensure_session(conn, session_id)
        conn.execute("UPDATE sessions SET user_id=? WHERE id=?", (user_id, session_id))
        conn.commit()


def get_user_sessions(user_id: str) -> List[Dict[str, Any]]:
    with database_connection() as conn:
        rows = conn.execute(
            "SELECT id, last_career, last_intent, target_career, updated_at FROM sessions WHERE user_id=? ORDER BY updated_at DESC",
            (user_id,)
        ).fetchall()
        return [dict(r) for r in rows]

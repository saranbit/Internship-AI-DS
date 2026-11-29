from fastapi.testclient import TestClient
from backend.app.main import app
from backend.app.services.voice_service import clean_text_for_speech, synthesize_speech_base64

client = TestClient(app)


def test_clean_text_for_speech():
    raw_markdown = "### Hello **World**! Check out `print('hello')` and [link](https://example.com)."
    cleaned = clean_text_for_speech(raw_markdown)
    assert "#" not in cleaned
    assert "*" not in cleaned
    assert "`" not in cleaned
    assert "https://" not in cleaned
    assert "Hello World" in cleaned


def test_voice_synthesize_endpoint():
    res = client.post("/api/voice/synthesize", json={
        "text": "Hello candidate, your career journey begins now.",
        "rate": 180,
        "engine": "pyttsx3"
    })
    assert res.status_code == 200
    data = res.json()
    assert data["success"] is True
    assert len(data["audio_base64"]) > 1000

import io
import os
import re
import base64
import tempfile
from typing import Dict, Any, Optional

# Audio packages
try:
    import speech_recognition as sr
    SR_AVAILABLE = True
except ImportError:
    SR_AVAILABLE = False

try:
    import pyttsx3
    PYTTSX3_AVAILABLE = True
except ImportError:
    PYTTSX3_AVAILABLE = False

try:
    from gtts import gTTS
    GTTS_AVAILABLE = True
except ImportError:
    GTTS_AVAILABLE = False


def clean_text_for_speech(text: str) -> str:
    """Removes markdown symbols, URLs, and code blocks for smooth speech playback."""
    if not text:
        return ""
    # Remove code blocks
    s = re.sub(r"```[\s\S]*?```", " Code snippet omitted. ", text)
    # Remove inline code
    s = re.sub(r"`([^`]+)`", r"\1", s)
    # Remove markdown headers and list bullets
    s = re.sub(r"[#*_~>]+", "", s)
    # Remove URLs
    s = re.sub(r"https?://\S+", "", s)
    # Condense whitespace
    s = re.sub(r"\s+", " ", s).strip()
    return s


def transcribe_audio_file(file_bytes: bytes, file_format: str = "wav") -> Dict[str, Any]:
    """Transcribes an uploaded audio file using SpeechRecognition."""
    if not SR_AVAILABLE:
        return {
            "success": False,
            "text": "",
            "error": "SpeechRecognition library is not installed on the server. Please use browser microphone voice recognition."
        }

    recognizer = sr.Recognizer()

    try:
        # Write to temporary file for audio reader
        with tempfile.NamedTemporaryFile(suffix=f".{file_format}", delete=False) as tmp:
            tmp.write(file_bytes)
            tmp_path = tmp.name

        try:
            with sr.AudioFile(tmp_path) as source:
                audio_data = recognizer.record(source)
                text = recognizer.recognize_google(audio_data)
                return {"success": True, "text": text, "error": None}
        except sr.UnknownValueError:
            return {"success": False, "text": "", "error": "No clear speech could be recognized. Please speak clearly into your microphone."}
        except sr.RequestError as e:
            return {"success": False, "text": "", "error": f"Speech recognition service request error: {str(e)}"}
        finally:
            if os.path.exists(tmp_path):
                os.remove(tmp_path)

    except Exception as e:
        return {"success": False, "text": "", "error": f"Audio processing error: {str(e)}"}


def synthesize_speech_base64(text: str, engine_choice: str = "pyttsx3", rate: int = 175) -> Dict[str, Any]:
    """
    Synthesizes speech and returns base64-encoded audio for frontend playback.
    Tries pyttsx3 offline first, then gTTS, with graceful failure.
    """
    cleaned = clean_text_for_speech(text)
    if not cleaned:
        return {"success": False, "audio_base64": "", "error": "Empty text provided for synthesis"}

    # Attempt pyttsx3
    if engine_choice == "pyttsx3" and PYTTSX3_AVAILABLE:
        try:
            with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as tmp:
                tmp_path = tmp.name

            try:
                engine = pyttsx3.init()
                engine.setProperty("rate", rate)
                # Prioritize female voice (e.g. Microsoft Zira on Windows)
                try:
                    v_list = engine.getProperty("voices")
                    for v in v_list:
                        v_name = v.name.lower()
                        if "zira" in v_name or "female" in v_name or "hazel" in v_name or "eva" in v_name:
                            engine.setProperty("voice", v.id)
                            break
                except Exception:
                    pass
                engine.save_to_file(cleaned[:1000], tmp_path)
                engine.runAndWait()

                if os.path.exists(tmp_path) and os.path.getsize(tmp_path) > 0:
                    with open(tmp_path, "rb") as f:
                        b64_audio = base64.b64encode(f.read()).decode("utf-8")
                    return {"success": True, "audio_base64": b64_audio, "format": "audio/wav", "error": None}
            finally:
                if os.path.exists(tmp_path):
                    os.remove(tmp_path)
        except Exception:
            pass  # Fall back to gTTS if available

    # Fall back to gTTS
    if GTTS_AVAILABLE:
        try:
            tts = gTTS(text=cleaned[:500], lang="en")
            fp = io.BytesIO()
            tts.write_to_fp(fp)
            fp.seek(0)
            b64_audio = base64.b64encode(fp.read()).decode("utf-8")
            return {"success": True, "audio_base64": b64_audio, "format": "audio/mp3", "error": None}
        except Exception as e:
            return {"success": False, "audio_base64": "", "error": f"gTTS failed: {str(e)}"}

    return {
        "success": False,
        "audio_base64": "",
        "error": "Native TTS engine unavailable. Please use browser Web Speech synthesis for audio playback."
    }

"""
Document Parser for Resume Uploads
Supports .txt, .docx, and .pdf extraction using pure Python standard library.
"""

import io
import re
import zlib
import zipfile
import xml.etree.ElementTree as ET
from typing import Tuple

def extract_text_from_txt(data: bytes) -> str:
    for encoding in ("utf-8", "utf-16", "latin-1", "cp1252"):
        try:
            return data.decode(encoding)
        except UnicodeDecodeError:
            continue
    return data.decode("utf-8", errors="ignore")


def extract_text_from_docx(data: bytes) -> str:
    try:
        with zipfile.ZipFile(io.BytesIO(data)) as z:
            xml_content = z.read("word/document.xml")
            tree = ET.fromstring(xml_content)
            # Find all text elements in document
            ns = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
            texts = []
            for node in tree.iter():
                if node.tag.endswith("t") and node.text:
                    texts.append(node.text)
            return " ".join(texts)
    except Exception as e:
        return f"Error extracting DOCX: {e}"


def extract_text_from_pdf(data: bytes) -> str:
    """
    Extracts text streams from PDF bytes without requiring external C extensions.
    Decodes FlateDecode stream blocks and extracts text from BT ... ET blocks.
    """
    extracted_text = []

    try:
        # Match stream objects in PDF
        stream_pattern = re.compile(b"stream\r?\n(.*?)\r?\nendstream", re.DOTALL)
        for match in stream_pattern.finditer(data):
            stream_data = match.group(1)
            # Try decompressing FlateDecode
            decompressed = None
            try:
                decompressed = zlib.decompress(stream_data)
            except Exception:
                try:
                    decompressed = zlib.decompress(stream_data, -15)
                except Exception:
                    decompressed = stream_data

            if decompressed:
                # Extract text inside parenthesis (text) Tj or [(text)] TJ
                # Also clean PDF glyph and encoding artifacts
                text_matches = re.findall(rb"\((.*?)\)\s*Tj", decompressed)
                if not text_matches:
                    text_matches = re.findall(rb"\[(.*?)\]\s*TJ", decompressed)
                    # Extract strings within bracketed TJ array
                    cleaned_items = []
                    for array_chunk in text_matches:
                        parts = re.findall(rb"\((.*?)\)", array_chunk)
                        cleaned_items.extend(parts)
                    text_matches = cleaned_items

                for chunk in text_matches:
                    try:
                        clean_str = chunk.decode("utf-8", errors="ignore")
                        clean_str = re.sub(r"\\[0-9]{3}", " ", clean_str)
                        clean_str = re.sub(r"\\[rntb]", " ", clean_str)
                        clean_str = clean_str.replace("\\(", "(").replace("\\)", ")")
                        if clean_str.strip():
                            extracted_text.append(clean_str.strip())
                    except Exception:
                        continue

        if extracted_text:
            return " ".join(extracted_text)
    except Exception as e:
        pass

    # Fallback: extract plain ASCII text sequences if stream parsing was partial
    ascii_strings = re.findall(rb"[A-Za-z0-9,.\-_@:;/\(\)\s]{4,}", data)
    fallback_strings = [s.decode("latin-1", errors="ignore").strip() for s in ascii_strings if len(s.strip()) > 3]
    return " ".join(fallback_strings[:500])


def parse_resume_document(filename: str, content: bytes) -> Tuple[bool, str]:
    """
    Parses uploaded file content based on filename extension.
    Returns (success: bool, text_content: str).
    """
    fn = filename.lower()
    if fn.endswith(".txt"):
        text = extract_text_from_txt(content)
        return True, text
    elif fn.endswith(".docx"):
        text = extract_text_from_docx(content)
        return bool(text.strip()), text
    elif fn.endswith(".pdf"):
        text = extract_text_from_pdf(content)
        return bool(text.strip()), text
    else:
        # Default try text decode
        text = extract_text_from_txt(content)
        return bool(text.strip()), text

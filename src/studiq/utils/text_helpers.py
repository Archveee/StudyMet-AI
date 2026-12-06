import re
import hashlib

def count_words(text: str) -> int:
    if not text:
        return 0
    words = re.findall(r"\b[\w'-]+\b", text, flags=re.UNICODE)
    return len(words)

def generate_document_id(content: str) -> str:
    digest = hashlib.sha256(content.encode("utf-8", errors="ignore")).hexdigest()[:8].upper()
    return f"DOC-{digest}"
import re

def clean_text(text: str) -> str:
    if not text:
        return ""
    text = re.sub(r"\r\n|\r", "\n", text)
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()

def chunk_text(pages_or_segments: list[dict], chunk_size: int = 1200, overlap: int = 200) -> list[dict]:
    """
    Memecah daftar halaman PDF atau segmen YouTube menjadi potongan teks (chunks)
    dengan tetap menyimpan referensi sumbernya.
    """
    chunks = []
    chunk_idx = 1

    for item in pages_or_segments:
        raw_text = clean_text(item.get("text", ""))
        ref_label = item.get("ref", "Umum")
        if not raw_text:
            continue

        start = 0
        while start < len(raw_text):
            end = start + chunk_size
            piece = raw_text[start:end].strip()
            if piece:
                chunks.append({
                    "chunk_id": f"CH-{chunk_idx:03d}",
                    "ref": ref_label,
                    "text": piece
                })
                chunk_idx += 1
            start += max(1, chunk_size - overlap)

    return chunks
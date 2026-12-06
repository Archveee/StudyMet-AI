import re

MAX_PDF_SIZE_MB = 20

def validate_pdf(uploaded_file) -> tuple[bool, str]:
    if uploaded_file is None:
        return False, "Silakan unggah file PDF terlebih dahulu."
    if not uploaded_file.name.lower().endswith(".pdf"):
        return False, "Format file harus berupa PDF (.pdf)."
    size_mb = uploaded_file.size / (1024 * 1024)
    if size_mb > MAX_PDF_SIZE_MB:
        return False, f"Ukuran file terlalu besar ({size_mb:.1f} MB). Maksimal {MAX_PDF_SIZE_MB} MB."
    return True, "Valid"

def extract_youtube_video_id(url: str) -> str | None:
    if not url:
        return None
    patterns = [
        r"(?:v=|\/)([0-9A-Za-z_-]{11}).*",
        r"(?:youtu\.be\/)([0-9A-Za-z_-]{11})",
        r"(?:embed\/)([0-9A-Za-z_-]{11})",
        r"(?:shorts\/)([0-9A-Za-z_-]{11})"
    ]
    for pattern in patterns:
        match = re.search(pattern, url.strip())
        if match:
            return match.group(1)
    return None

def validate_youtube_url(url: str) -> tuple[bool, str]:
    if not url or not url.strip():
        return False, "Silakan masukkan tautan video YouTube."
    if "youtube.com" not in url and "youtu.be" not in url:
        return False, "URL harus berasal dari domain YouTube (youtube.com atau youtu.be)."
    video_id = extract_youtube_video_id(url)
    if not video_id:
        return False, "Video ID YouTube tidak ditemukan pada tautan tersebut."
    return True, video_id
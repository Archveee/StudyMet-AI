from youtube_transcript_api import YouTubeTranscriptApi
from studiq.services.text_service import clean_text

def _format_timestamp(seconds: float) -> str:
    mins = int(seconds // 60)
    secs = int(seconds % 60)
    return f"{mins:02d}:{secs:02d}"

def fetch_transcript(video_id: str, languages: list[str] = None) -> dict:
    if languages is None:
        languages = ["id", "en"]

    try:
        ytt_api = YouTubeTranscriptApi()
        transcript_list = ytt_api.list(video_id)
        try:
            transcript = transcript_list.find_transcript(languages)
        except Exception:
            # Ambil bahasa apa pun yang tersedia jika id/en tidak ditemukan
            transcript = next(iter(transcript_list))
        fetched = transcript.fetch()
    except Exception as e:
        raise ValueError(
            f"Transkrip tidak tersedia untuk video ini (kemungkinan subtitle dinonaktifkan). Detail: {e}"
        )

    segments_data = []
    full_text_parts = []
    buffer_text = []
    buffer_start = 0.0

    for idx, entry in enumerate(fetched):
        text_piece = entry.text if hasattr(entry, "text") else entry.get("text", "")
        start_sec = entry.start if hasattr(entry, "start") else entry.get("start", 0.0)
        cleaned_piece = clean_text(text_piece)
        if not cleaned_piece:
            continue

        if not buffer_text:
            buffer_start = start_sec

        buffer_text.append(cleaned_piece)
        full_text_parts.append(cleaned_piece)

        # Kelompokkan per ~15 baris subtitle agar referensi timestamp rapi
        if len(buffer_text) >= 15 or idx == len(fetched) - 1:
            ts_label = f"Menit {_format_timestamp(buffer_start)}"
            segments_data.append({
                "ref": ts_label,
                "text": " ".join(buffer_text)
            })
            buffer_text = []

    full_text = clean_text(" ".join(full_text_parts))
    if len(full_text) < 30:
        raise ValueError("Transkrip video terlalu pendek atau kosong.")

    return {
        "text": full_text,
        "pages_data": segments_data,
        "language": getattr(transcript, "language_code", "unknown"),
        "video_id": video_id
    }
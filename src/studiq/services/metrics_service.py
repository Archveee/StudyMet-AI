from studiq.utils.text_helpers import count_words

def calculate_metrics(original_text: str, summary_text: str, reading_speed: int = 200) -> dict:
    original_words = count_words(original_text)
    summary_words = count_words(summary_text)
    reduced_words = max(0, original_words - summary_words)

    reduction_percentage = (
        (reduced_words / original_words) * 100
        if original_words > 0 else 0.0
    )

    speed = max(1, reading_speed)
    original_time = original_words / speed
    summary_time = summary_words / speed
    saved_time = max(0.0, original_time - summary_time)

    return {
        "original_words": original_words,
        "summary_words": summary_words,
        "reduced_words": reduced_words,
        "reduction_percentage": round(reduction_percentage, 1),
        "original_reading_minutes": round(original_time, 1),
        "summary_reading_minutes": round(summary_time, 1),
        "estimated_time_saved": round(saved_time, 1)
    }
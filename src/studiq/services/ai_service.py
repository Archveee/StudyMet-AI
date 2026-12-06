from studiq.ai.prompts import build_summary_prompt
from studiq.ai.provider import generate_structured_response
from studiq.ai.response_parser import parse_ai_response
from studiq.schemas.summary_schema import SummaryResult

def generate_summary(api_key: str, text: str, style: str, title: str) -> dict:
    prompt = build_summary_prompt(text=text, style=style, title=title)
    last_error = None
    for _ in range(2):  # Maksimal 1x percobaan ulang jika validasi JSON gagal
        try:
            raw_json = generate_structured_response(
                api_key=api_key,
                prompt=prompt,
                response_schema=SummaryResult,
            )
            return parse_ai_response(raw_json, SummaryResult)
        except Exception as e:
            last_error = e
    raise RuntimeError(f"Gagal menghasilkan ringkasan terstruktur: {last_error}")

def summary_to_plain_text(summary: dict) -> str:
    parts = [
        summary.get("title", ""),
        summary.get("overview", ""),
    ]
    for kp in summary.get("key_points", []):
        parts.append(f"{kp.get('heading', '')}: {kp.get('content', '')}")
    parts.extend(summary.get("key_takeaways", []))
    for term in summary.get("important_terms", []):
        parts.append(f"{term.get('term', '')}: {term.get('definition', '')}")
    return "\n".join(parts)
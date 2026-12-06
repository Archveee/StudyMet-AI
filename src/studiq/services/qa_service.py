from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from studiq.ai.prompts import build_qa_prompt
from studiq.ai.provider import generate_structured_response
from studiq.ai.response_parser import parse_ai_response
from studiq.schemas.qa_schema import QAResponse

def retrieve_relevant_chunks(chunks: list[dict], query: str, top_k: int = 4) -> list[dict]:
    if not chunks or not query.strip():
        return []

    corpus = [c["text"] for c in chunks]
    vectorizer = TfidfVectorizer(stop_words=None)
    try:
        tfidf_matrix = vectorizer.fit_transform(corpus + [query])
    except ValueError:
        return chunks[:top_k]

    similarities = cosine_similarity(tfidf_matrix[-1], tfidf_matrix[:-1]).flatten()
    ranked_indices = similarities.argsort()[::-1]

    selected = []
    for idx in ranked_indices[:top_k]:
        if similarities[idx] > 0.01:
            selected.append(chunks[idx])

    # Fallback jika kemiripan kata sangat rendah, tetap kirim potongan awal sebagai konteks dasar
    if not selected:
        selected = chunks[:min(2, len(chunks))]

    return selected

def answer_question(api_key: str, chunks: list[dict], question: str) -> dict:
    relevant_chunks = retrieve_relevant_chunks(chunks, question, top_k=4)
    if not relevant_chunks:
        return {
            "answer": "Konteks materi belum tersedia. Silakan proses dokumen atau video terlebih dahulu.",
            "confidence": "low",
            "references": [],
            "follow_up_questions": []
        }

    prompt = build_qa_prompt(question=question, context_chunks=relevant_chunks)
    raw_json = generate_structured_response(
        api_key=api_key,
        prompt=prompt,
        response_schema=QAResponse
    )
    result = parse_ai_response(raw_json, QAResponse)

    # Pastikan referensi sumber selalu mencerminkan chunk yang dipakai jika AI mengosongkannya
    if not result.get("references"):
        result["references"] = list(dict.fromkeys(c["ref"] for c in relevant_chunks))
    return result
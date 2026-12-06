import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from studiq.services.export_service import export_pdf, export_docx

def test_export_documents():
    summary = {
        "title": "Uji Coba Ringkasan",
        "overview": "Ini adalah gambaran umum materi.",
        "key_points": [{"heading": "Poin 1", "content": "Isi poin pertama."}],
        "key_takeaways": ["Kesimpulan 1"],
        "important_terms": [{"term": "AI", "definition": "Kecerdasan Buatan"}]
    }
    quiz = {
        "questions": [
            {
                "question": "Apa itu AI?",
                "options": [
                    {"id": "A", "text": "Kecerdasan Buatan"},
                    {"id": "B", "text": "Air"},
                    {"id": "C", "text": "Api"},
                    {"id": "D", "text": "Angin"},
                ],
                "correct_answer": "A",
                "explanation": "AI adalah singkatan dari Artificial Intelligence."
            }
        ]
    }
    pdf_bytes = export_pdf("Materi Uji", summary, quiz)
    docx_bytes = export_docx("Materi Uji", summary, quiz)
    assert pdf_bytes.startswith(b"%PDF")
    assert len(docx_bytes) > 1000
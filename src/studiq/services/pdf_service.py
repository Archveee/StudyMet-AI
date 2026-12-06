from pypdf import PdfReader
from studiq.services.text_service import clean_text

def extract_pdf_text(uploaded_file) -> dict:
    try:
        reader = PdfReader(uploaded_file)
    except Exception as e:
        raise ValueError(f"File PDF rusak atau terenkripsi sehingga tidak dapat dibaca: {e}")

    total_pages = len(reader.pages)
    if total_pages == 0:
        raise ValueError("Dokumen PDF kosong (0 halaman).")

    pages_data = []
    full_text_parts = []

    for idx, page in enumerate(reader.pages, start=1):
        extracted = clean_text(page.extract_text() or "")
        if extracted:
            pages_data.append({
                "ref": f"Halaman {idx}",
                "text": extracted
            })
            full_text_parts.append(f"[Halaman {idx}]\n{extracted}")

    full_text = "\n\n".join(full_text_parts).strip()
    if len(full_text) < 50:
        raise ValueError(
            "Teks tidak dapat diekstrak dari PDF ini. Kemungkinan dokumen berupa hasil scan gambar (membutuhkan OCR)."
        )

    return {
        "text": full_text,
        "pages_data": pages_data,
        "total_pages": total_pages
    }
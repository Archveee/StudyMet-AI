from io import BytesIO
from datetime import datetime
from xml.sax.saxutils import escape
from docx import Document
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer

def export_docx(
    title: str,
    summary: dict,
    quiz: dict | None = None,
    include_quiz: bool = True,
    include_answers: bool = True
) -> bytes:
    doc = Document()
    doc.add_heading("STUDIQ AI — HASIL PEMBELAJARAN", 0)
    doc.add_paragraph(f"Materi: {title}")
    doc.add_paragraph(f"Tanggal Pembuatan: {datetime.now().strftime('%d %B %Y')}")

    # BAB I — RINGKASAN
    doc.add_heading("BAB I — RINGKASAN MATERI", level=1)
    doc.add_heading(summary.get("title", "Ringkasan"), level=2)
    doc.add_paragraph(summary.get("overview", ""))

    doc.add_heading("Poin-Poin Utama", level=2)
    for point in summary.get("key_points", []):
        p = doc.add_paragraph(style="List Bullet")
        run_head = p.add_run(f"{point['heading']}: ")
        run_head.bold = True
        p.add_run(point["content"])

    if summary.get("key_takeaways"):
        doc.add_heading("Kesimpulan Utama", level=2)
        for item in summary["key_takeaways"]:
            doc.add_paragraph(item, style="List Bullet")

    if summary.get("important_terms"):
        doc.add_heading("Istilah Penting", level=2)
        for term in summary["important_terms"]:
            p = doc.add_paragraph(style="List Bullet")
            r = p.add_run(f"{term['term']}: ")
            r.bold = True
            p.add_run(term["definition"])

    # BAB II — KUIS
    if include_quiz and quiz:
        doc.add_page_break()
        doc.add_heading("BAB II — KUIS EVALUASI PEMAHAMAN", level=1)
        for idx, q in enumerate(quiz.get("questions", []), start=1):
            doc.add_heading(f"{idx}. {q['question']}", level=3)
            for opt in q.get("options", []):
                doc.add_paragraph(f"{opt['id']}. {opt['text']}")
            if include_answers:
                ans_p = doc.add_paragraph()
                ans_run = ans_p.add_run(f"Kunci Jawaban: {q['correct_answer']}")
                ans_run.bold = True
                doc.add_paragraph(f"Pembahasan: {q['explanation']}")

    buffer = BytesIO()
    doc.save(buffer)
    buffer.seek(0)
    return buffer.getvalue()

def export_pdf(
    title: str,
    summary: dict,
    quiz: dict | None = None,
    include_quiz: bool = True,
    include_answers: bool = True
) -> bytes:
    buffer = BytesIO()
    doc = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=45,
        leftMargin=45,
        topMargin=45,
        bottomMargin=45
    )

    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        "StudIQTitle",
        parent=styles["Heading1"],
        fontSize=18,
        textColor=colors.HexColor("#243B53"),
        spaceAfter=6
    )
    h1_style = ParagraphStyle(
        "StudIQH1",
        parent=styles["Heading2"],
        fontSize=14,
        textColor=colors.HexColor("#4F7C78"),
        spaceBefore=14,
        spaceAfter=6
    )
    h2_style = ParagraphStyle(
        "StudIQH2",
        parent=styles["Heading3"],
        fontSize=11,
        textColor=colors.HexColor("#243B53"),
        spaceBefore=8,
        spaceAfter=4
    )
    body_style = ParagraphStyle(
        "StudIQBody",
        parent=styles["Normal"],
        fontSize=10,
        leading=14,
        textColor=colors.HexColor("#263238"),
        spaceAfter=6
    )

    story = []
    story.append(Paragraph("STUDIQ AI — HASIL PEMBELAJARAN", title_style))
    story.append(Paragraph(f"<b>Materi:</b> {escape(title)}", body_style))
    story.append(Paragraph(f"<b>Tanggal:</b> {datetime.now().strftime('%d %B %Y')}", body_style))
    story.append(Spacer(1, 10))

    # BAB I
    story.append(Paragraph("BAB I — RINGKASAN MATERI", h1_style))
    story.append(Paragraph(f"<b>{escape(summary.get('title', ''))}</b>", h2_style))
    story.append(Paragraph(escape(summary.get("overview", "")), body_style))

    story.append(Paragraph("Poin-Poin Utama", h2_style))
    for idx, point in enumerate(summary.get("key_points", []), start=1):
        story.append(
            Paragraph(f"{idx}. <b>{escape(point['heading'])}:</b> {escape(point['content'])}", body_style)
        )

    if summary.get("key_takeaways"):
        story.append(Paragraph("Kesimpulan Utama", h2_style))
        for item in summary["key_takeaways"]:
            story.append(Paragraph(f"• {escape(item)}", body_style))

    if summary.get("important_terms"):
        story.append(Paragraph("Istilah Penting", h2_style))
        for term in summary["important_terms"]:
            story.append(
                Paragraph(f"• <b>{escape(term['term'])}:</b> {escape(term['definition'])}", body_style)
            )

    # BAB II
    if include_quiz and quiz:
        story.append(Spacer(1, 14))
        story.append(Paragraph("BAB II — KUIS EVALUASI PEMAHAMAN", h1_style))
        for idx, q in enumerate(quiz.get("questions", []), start=1):
            story.append(Paragraph(f"<b>{idx}. {escape(q['question'])}</b>", body_style))
            for opt in q.get("options", []):
                story.append(Paragraph(f"&nbsp;&nbsp;&nbsp;{opt['id']}. {escape(opt['text'])}", body_style))
            if include_answers:
                story.append(
                    Paragraph(
                        f"<i><b>Kunci Jawaban: {q['correct_answer']}</b> — {escape(q['explanation'])}</i>",
                        body_style
                    )
                )
            story.append(Spacer(1, 6))

    doc.build(story)
    buffer.seek(0)
    return buffer.getvalue()
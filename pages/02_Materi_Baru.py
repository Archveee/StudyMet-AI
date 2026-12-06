import sys
from pathlib import Path
import streamlit as st

SRC_DIR = Path(__file__).resolve().parents[1] / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from studiq.ui.styles import apply_custom_styles
from studiq.ui.sidebar import render_sidebar
from studiq.utils.validators import validate_pdf, validate_youtube_url
from studiq.utils.text_helpers import generate_document_id
from studiq.services.pdf_service import extract_pdf_text
from studiq.services.youtube_service import fetch_transcript
from studiq.services.text_service import clean_text, chunk_text
from studiq.services.ai_service import generate_summary, summary_to_plain_text
from studiq.services.quiz_service import generate_quiz
from studiq.services.metrics_service import calculate_metrics
from studiq.repositories.history_repository import save_study_session

st.set_page_config(page_title="Materi Baru — StudIQ AI", page_icon=":material/school:", layout="wide")
apply_custom_styles("Materi_Baru")
render_sidebar()

# Vibrant Header Banner
st.markdown("""
<div style="
    background: linear-gradient(125deg, rgba(99, 102, 241, 0.25) 0%, rgba(139, 92, 246, 0.18) 50%, rgba(6, 182, 212, 0.22) 100%);
    border: 1px solid rgba(129, 140, 248, 0.35);
    border-radius: 18px;
    padding: 22px 26px;
    margin-bottom: 20px;
    box-shadow: 0 10px 28px rgba(79, 70, 229, 0.18);
">
    <span style="
        background: linear-gradient(135deg, rgba(236, 72, 153, 0.25), rgba(139, 92, 246, 0.25));
        color: #F9A8D4;
        border: 1px solid rgba(244, 114, 182, 0.4);
        padding: 3px 11px;
        border-radius: 999px;
        font-size: 0.7rem;
        font-weight: 800;
        text-transform: uppercase;
        letter-spacing: 0.08em;
    ">Studio Pemrosesan AI</span>
    <h1 style="
        margin: 8px 0 4px 0;
        font-size: 1.9rem;
        font-weight: 800;
        background: linear-gradient(90deg, #FFFFFF 0%, #BAE6FD 60%, #DDD6FE 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    ">
        Tambahkan Materi Baru
    </h1>
    <p style="margin:0; color:#CBD5E1; font-size:0.92rem;">
        Unggah dokumen PDF atau masukkan link YouTube untuk menghasilkan ringkasan terstruktur dan soal kuis otomatis.
    </p>
</div>
""", unsafe_allow_html=True)

# Langkah 1: Sumber Materi
with st.container(border=True):
    st.markdown("#### :material/upload_file: 1. Pilih Sumber Pembelajaran")
    source_choice = st.radio(
        "Sumber Materi:",
        options=["Upload File PDF", "Link Video YouTube"],
        horizontal=True,
        label_visibility="collapsed"
    )

    uploaded_pdf = None
    youtube_url = ""
    manual_transcript = ""

    if "PDF" in source_choice:
        uploaded_pdf = st.file_uploader(
            "Unggah modul, jurnal, atau slide kuliah (.pdf, maksimal 20 MB)",
            type=["pdf"]
        )
        if uploaded_pdf is not None:
            size_mb = uploaded_pdf.size / (1024 * 1024)
            st.caption(f":material/description: File terpilih: **{uploaded_pdf.name}** ({size_mb:.2f} MB)")
    else:
        youtube_url = st.text_input(
            "Tautan Video YouTube",
            placeholder="https://www.youtube.com/watch?v=..."
        )
        with st.expander("Opsi Cadangan: Tempel Transkrip Manual (jika video tanpa subtitle)", icon=":material/edit_note:"):
            manual_transcript = st.text_area(
                "Tempel teks transkrip video di sini:",
                height=130,
                placeholder="Salin dan tempel teks materi dari video..."
            )

# Langkah 2: Konfigurasi AI
with st.container(border=True):
    st.markdown("#### :material/tune: 2. Konfigurasi Ringkasan & Kuis")
    col1, col2, col3 = st.columns([1.3, 1, 1])

    with col1:
        style_label = st.selectbox(
            "Gaya Ringkasan",
            options=[
                "Bullet Points — Poin Terstruktur",
                "TL;DR — Ringkasan Super Singkat",
                "ELI5 — Penjelasan Bahasa Sederhana"
            ]
        )
        if "Bullet" in style_label:
            selected_style = "bullet_points"
        elif "TL;DR" in style_label:
            selected_style = "tldr"
        else:
            selected_style = "eli5"

    with col2:
        num_questions = st.slider("Jumlah Soal Kuis", min_value=5, max_value=15, value=10)

    with col3:
        diff_label = st.selectbox(
            "Tingkat Kesulitan",
            options=["Mudah (Easy)", "Sedang (Medium)", "Sulit (Hard)"],
            index=1
        )
        diff_map = {"Mudah (Easy)": "easy", "Sedang (Medium)": "medium", "Sulit (Hard)": "hard"}
        selected_diff = diff_map[diff_label]

st.markdown("<div style='height: 8px;'></div>", unsafe_allow_html=True)

if st.button("Proses Materi dengan AI", icon=":material/auto_awesome:", type="primary", use_container_width=True):
    api_key = st.session_state.get("api_key", "")
    if not api_key:
        st.error("Harap masukkan **Gemini API Key** terlebih dahulu pada sidebar sebelah kiri.", icon=":material/key:")
        st.stop()

    try:
        with st.status("Memproses materi pembelajaran...", expanded=True) as status:
            st.write(":material/looks_one: Memvalidasi dan mengekstrak teks materi...")
            if "PDF" in source_choice:
                is_valid, msg = validate_pdf(uploaded_pdf)
                if not is_valid:
                    st.error(msg)
                    st.stop()
                extracted = extract_pdf_text(uploaded_pdf)
                raw_text = extracted["text"]
                pages_data = extracted["pages_data"]
                source_type = "pdf"
                source_name = uploaded_pdf.name
                meta_info = f"PDF • {extracted['total_pages']} halaman"
            else:
                if manual_transcript.strip():
                    raw_text = clean_text(manual_transcript)
                    pages_data = [{"ref": "Transkrip Manual", "text": raw_text}]
                    source_type = "youtube"
                    source_name = youtube_url.strip() or "Transkrip Video Manual"
                    meta_info = "YouTube • Transkrip Manual"
                else:
                    is_valid, result_or_msg = validate_youtube_url(youtube_url)
                    if not is_valid:
                        st.error(result_or_msg)
                        st.stop()
                    yt_data = fetch_transcript(result_or_msg)
                    raw_text = yt_data["text"]
                    pages_data = yt_data["pages_data"]
                    source_type = "youtube"
                    source_name = f"YouTube ({yt_data['video_id']})"
                    meta_info = f"YouTube • Bahasa: {yt_data['language']}"

            doc_id = generate_document_id(raw_text + selected_style + str(num_questions))
            chunks = chunk_text(pages_data)

            st.write(":material/looks_two: Menyusun ringkasan terstruktur dengan AI...")
            summary_data = generate_summary(
                api_key=api_key,
                text=raw_text,
                style=selected_style,
                title=source_name
            )

            st.write(f":material/looks_3: Membuat {num_questions} soal kuis evaluasi...")
            quiz_data = generate_quiz(
                api_key=api_key,
                text=raw_text,
                num_questions=num_questions,
                difficulty=selected_diff,
                title=source_name
            )

            st.write(":material/looks_4: Menghitung statistik efisiensi dan waktu baca...")
            summary_plain = summary_to_plain_text(summary_data)
            metrics_data = calculate_metrics(
                original_text=raw_text,
                summary_text=summary_plain,
                reading_speed=st.session_state.get("reading_speed", 200)
            )

            st.session_state.update({
                "doc_id": doc_id,
                "source_type": source_type,
                "source_name": source_name,
                "source_text": raw_text,
                "source_metadata": {"info": meta_info},
                "summary": summary_data,
                "metrics": metrics_data,
                "quiz": quiz_data,
                "quiz_answers": {},
                "quiz_submitted": False,
                "quiz_score": None,
                "chat_history": [],
                "chunks": chunks
            })

            save_study_session(
                doc_id=doc_id,
                title=summary_data.get("title", source_name),
                source_type=source_type,
                source_name=source_name,
                summary=summary_data,
                quiz=quiz_data,
                metrics=metrics_data,
                chunks=chunks
            )

            status.update(label="Materi berhasil diproses!", state="complete", expanded=False)

        st.switch_page("pages/03_Ruang_Belajar.py")

    except Exception as e:
        st.error(f"Terjadi kesalahan saat memproses materi: {e}")
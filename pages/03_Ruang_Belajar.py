import sys
from pathlib import Path
import streamlit as st

SRC_DIR = Path(__file__).resolve().parents[1] / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from studiq.ui.styles import apply_custom_styles
from studiq.ui.sidebar import render_sidebar
from studiq.ui.components import render_empty_state
from studiq.services.quiz_service import calculate_score
from studiq.services.qa_service import answer_question
from studiq.services.export_service import export_pdf, export_docx
from studiq.repositories.history_repository import update_quiz_score

st.set_page_config(page_title="Ruang Belajar — StudIQ AI", page_icon=":material/school:", layout="wide")
apply_custom_styles("Ruang_Belajar")
render_sidebar()

if not st.session_state.get("summary") or not st.session_state.get("quiz"):
    st.title("Ruang Belajar")
    render_empty_state(
        title="Belum Ada Materi Aktif",
        description="Silakan proses PDF atau video YouTube terlebih dahulu melalui halaman Materi Baru, atau buka dari Riwayat.",
        button_label="Tambahkan Materi Baru",
        target_page="pages/02_Materi_Baru.py"
    )
    st.stop()

summary = st.session_state["summary"]
quiz = st.session_state["quiz"]
metrics = st.session_state["metrics"]
source_name = st.session_state.get("source_name", "Materi Belajar")
meta_info = st.session_state.get("source_metadata", {}).get("info", "")

# Header Materi Aktif Vibrant Aurora
st.markdown(f"""
<div style="
    background: linear-gradient(125deg, rgba(99, 102, 241, 0.25) 0%, rgba(139, 92, 246, 0.18) 50%, rgba(6, 182, 212, 0.22) 100%);
    border: 1px solid rgba(129, 140, 248, 0.35);
    border-radius: 18px;
    padding: 20px 26px;
    margin-bottom: 18px;
    box-shadow: 0 10px 28px rgba(79, 70, 229, 0.18);
">
    <div style="display:flex; align-items:center; gap:10px; flex-wrap:wrap; margin-bottom:8px;">
        <span style="
            background: rgba(16, 185, 129, 0.18);
            color: #6EE7B7;
            border: 1px solid rgba(52, 211, 153, 0.38);
            padding: 3px 11px;
            border-radius: 999px;
            font-size: 0.72rem;
            font-weight: 800;
            letter-spacing: 0.05em;
        ">✓ MATERI AKTIF</span>
        <span style="
            background: rgba(56, 189, 248, 0.15);
            color: #7DD3FC;
            border: 1px solid rgba(56, 189, 248, 0.3);
            padding: 3px 11px;
            border-radius: 999px;
            font-size: 0.75rem;
            font-weight: 600;
        ">{meta_info} • {st.session_state.get('reading_speed', 200)} kata/menit</span>
    </div>
    <h1 style="
        margin:0;
        font-size:1.85rem;
        font-weight:800;
        background: linear-gradient(90deg, #FFFFFF 0%, #BAE6FD 65%, #DDD6FE 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        letter-spacing:-0.02em;
    ">
        {summary.get('title', source_name)}
    </h1>
</div>
""", unsafe_allow_html=True)

m1, m2, m3, m4 = st.columns(4)
m1.metric("Kata Asli", f"{metrics.get('original_words', 0):,}")
m2.metric("Kata Ringkasan", f"{metrics.get('summary_words', 0):,}")
m3.metric("Reduksi Teks", f"{metrics.get('reduction_percentage', 0)}%")
m4.metric("Waktu Baca Dihemat", f"{metrics.get('estimated_time_saved', 0)} mnt")

st.markdown("<div style='height: 10px;'></div>", unsafe_allow_html=True)

tab_overview, tab_summary, tab_quiz, tab_qa, tab_export = st.tabs([
    ":material/analytics: Overview",
    ":material/summarize: Ringkasan",
    ":material/quiz: Kuis Interaktif",
    ":material/forum: Tanya Materi",
    ":material/ios_share: Export Dokumen"
])

# --- TAB 1: OVERVIEW ---
with tab_overview:
    c1, c2 = st.columns(2)
    with c1:
        st.markdown(f"""
        <div class="card-box" style="border-left: 5px solid #38BDF8;">
            <h4 style="margin-top:0; display:flex; align-items:center; gap:8px; color:#7DD3FC !important;">
                <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#38BDF8" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/></svg>
                Detail Sumber Materi
            </h4>
            <p><b>Nama Sumber:</b> {source_name}</p>
            <p><b>Metadata:</b> {meta_info}</p>
            <p><b>Gaya Ringkasan:</b> <span style="color:#C084FC; font-weight:700;">{summary.get('style', '').upper()}</span></p>
            <p style="margin-bottom:0;"><b>Jumlah Soal Kuis:</b> {quiz.get('total_questions', 0)} soal ({quiz.get('difficulty', 'medium').capitalize()})</p>
        </div>
        """, unsafe_allow_html=True)
    with c2:
        st.markdown(f"""
        <div class="card-box" style="border-left: 5px solid #A855F7;">
            <h4 style="margin-top:0; display:flex; align-items:center; gap:8px; color:#D8B4FE !important;">
                <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#C084FC" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/></svg>
                Analisis Efisiensi Waktu Baca
            </h4>
            <p><b>Estimasi baca materi asli:</b> {metrics.get('original_reading_minutes', 0)} menit</p>
            <p><b>Estimasi baca ringkasan:</b> {metrics.get('summary_reading_minutes', 0)} menit</p>
            <p><b>Total kata direduksi:</b> {metrics.get('reduced_words', 0):,} kata</p>
            <p style="margin-bottom:0;"><b>Estimasi waktu dihemat:</b> <span style="color:#6EE7B7; font-weight:800;">{metrics.get('estimated_time_saved', 0)} menit</span></p>
        </div>
        """, unsafe_allow_html=True)

# --- TAB 2: RINGKASAN ---
with tab_summary:
    st.markdown(f"""
    <div class="card-box" style="
        background: linear-gradient(135deg, rgba(99, 102, 241, 0.18) 0%, rgba(6, 182, 212, 0.14) 100%);
        border-left: 5px solid #38BDF8;
    ">
        <div style="font-size:0.74rem; font-weight:800; color:#38BDF8; text-transform:uppercase; letter-spacing:0.08em; margin-bottom:6px;">
            Gambaran Umum Materi
        </div>
        <div style="color:#F8FAFC; font-size:0.96rem; line-height:1.65;">
            {summary.get("overview", "")}
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("#### :material/format_list_bulleted: Poin-Poin Utama")
    accent_colors = [
        ("#6366F1", "#A5B4FC", "rgba(99, 102, 241, 0.22)"),
        ("#06B6D4", "#67E8F9", "rgba(6, 182, 212, 0.22)"),
        ("#A855F7", "#D8B4FE", "rgba(168, 85, 247, 0.22)"),
        ("#10B981", "#6EE7B7", "rgba(16, 185, 129, 0.22)"),
        ("#F59E0B", "#FDE68A", "rgba(245, 158, 11, 0.22)"),
    ]
    for idx, point in enumerate(summary.get("key_points", []), start=1):
        border_c, text_c, bg_c = accent_colors[(idx - 1) % len(accent_colors)]
        st.markdown(f"""
        <div class="card-box" style="border-left: 4px solid {border_c};">
            <div style="display:flex; align-items:center; gap:10px; margin-bottom:6px;">
                <span style="
                    background: {bg_c};
                    color: {text_c};
                    border: 1px solid {border_c};
                    width: 28px; height: 28px;
                    border-radius: 9px;
                    display: inline-flex; align-items: center; justify-content: center;
                    font-size: 0.8rem; font-weight: 800;
                ">{idx}</span>
                <span style="font-size:1.04rem; font-weight:700; color:#F8FAFC;">{point['heading']}</span>
            </div>
            <div style="color:#CBD5E1; font-size:0.92rem; line-height:1.6; padding-left:38px;">
                {point['content']}
            </div>
        </div>
        """, unsafe_allow_html=True)

    col_tk, col_tm = st.columns(2)
    with col_tk:
        with st.container(border=True):
            st.markdown("#### :material/task_alt: Kesimpulan Utama")
            for item in summary.get("key_takeaways", []):
                st.markdown(f"- {item}")

    with col_tm:
        with st.container(border=True):
            st.markdown("#### :material/menu_book: Istilah Penting")
            terms = summary.get("important_terms", [])
            if terms:
                for t in terms:
                    st.markdown(f"- **{t['term']}**: {t['definition']}")
            else:
                st.caption("Tidak ada glosarium khusus pada ringkasan ini.")

# --- TAB 3: KUIS INTERAKTIF ---
with tab_quiz:
    questions = quiz.get("questions", [])
    with st.form(key=f"form_quiz_{quiz.get('quiz_id', '001')}"):
        st.markdown(f"#### :material/quiz: {quiz.get('title', 'Kuis Pemahaman Materi')}")
        st.caption(f"Total {len(questions)} soal pilihan ganda • Tingkat kesulitan: **{quiz.get('difficulty', 'medium').capitalize()}**")
        user_selections = {}

        for idx, q in enumerate(questions, start=1):
            with st.container(border=True):
                st.markdown(f"**Soal {idx} dari {len(questions)}:** {q['question']}")
                opts_map = {opt["id"]: f"{opt['id']}. {opt['text']}" for opt in q["options"]}
                prev_choice = st.session_state.get("quiz_answers", {}).get(q["question_id"])
                opt_keys = list(opts_map.keys())
                default_idx = opt_keys.index(prev_choice) if prev_choice in opt_keys else None

                choice = st.radio(
                    label=f"Jawaban soal {idx}:",
                    options=opt_keys,
                    format_func=lambda k, m=opts_map: m[k],
                    index=default_idx,
                    key=f"radio_{quiz.get('quiz_id')}_{q['question_id']}",
                    label_visibility="collapsed"
                )
                user_selections[q["question_id"]] = choice

        submitted = st.form_submit_button("Selesaikan & Nilai Kuis", icon=":material/check_circle:", type="primary", use_container_width=True)

    if submitted:
        if any(ans is None for ans in user_selections.values()):
            st.warning("Harap jawab seluruh pertanyaan sebelum mengirimkan kuis.", icon=":material/warning:")
        else:
            res = calculate_score(quiz, user_selections)
            st.session_state["quiz_answers"] = user_selections
            st.session_state["quiz_submitted"] = True
            st.session_state["quiz_score"] = res["score"]
            if st.session_state.get("doc_id"):
                update_quiz_score(st.session_state["doc_id"], res["score"])

    if st.session_state.get("quiz_submitted"):
        res = calculate_score(quiz, st.session_state["quiz_answers"])
        score_val = res["score"]
        score_color = "#10B981" if score_val >= 75 else ("#F59E0B" if score_val >= 50 else "#F43F5E")

        st.markdown(f"""
        <div class="card-box" style="
            background: linear-gradient(135deg, rgba(99, 102, 241, 0.2), rgba(16, 185, 129, 0.15));
            border-left: 5px solid {score_color};
            text-align:center;
        ">
            <div style="font-size:0.78rem; font-weight:800; color:#A5B4FC; text-transform:uppercase; letter-spacing:0.08em;">
                Hasil Evaluasi Kuis
            </div>
            <div style="font-size:2.5rem; font-weight:800; color:{score_color}; margin:4px 0;">
                {score_val} / 100
            </div>
            <div style="color:#E2E8F0; font-size:0.92rem;">
                Anda menjawab benar <b>{res['correct_count']}</b> dari <b>{res['total']}</b> soal.
            </div>
        </div>
        """, unsafe_allow_html=True)

        with st.expander("Lihat Pembahasan Lengkap & Kunci Jawaban", expanded=True, icon=":material/fact_check:"):
            for idx, q in enumerate(questions, start=1):
                user_ans = st.session_state["quiz_answers"].get(q["question_id"])
                corr_ans = q["correct_answer"]
                st.markdown(f"**{idx}. {q['question']}**")
                if user_ans == corr_ans:
                    st.markdown(f":material/check_circle: Jawaban Kamu: **{user_ans}** *(Benar)*")
                else:
                    st.markdown(f":material/cancel: Jawaban Kamu: **{user_ans}** | Kunci Jawaban: **{corr_ans}**")
                st.info(f"**Pembahasan:** {q['explanation']} *(Ref: {q.get('source_ref', '-')})*", icon=":material/lightbulb:")

# --- TAB 4: MINI Q&A (TANYA MATERI) ---
with tab_qa:
    st.markdown("#### :material/forum: Asisten Tanya Jawab Materi")
    st.caption("Ajukan pertanyaan spesifik mengenai isi dokumen/video. Sistem mencari potongan materi paling relevan sebelum menjawab.")

    if not st.session_state.get("chat_history"):
        st.info("Contoh pertanyaan: *'Apa kesimpulan utama dari materi ini?'* atau *'Jelaskan istilah penting yang dibahas.'*", icon=":material/tips_and_updates:")

    for msg in st.session_state.get("chat_history", []):
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])
            if msg.get("references"):
                st.caption(":material/bookmark: Referensi Sumber: " + ", ".join(msg["references"]))

    user_query = st.chat_input("Ketik pertanyaan Anda seputar materi ini...")
    if user_query:
        api_key = st.session_state.get("api_key", "")
        if not api_key:
            st.error("Masukkan Gemini API Key di sidebar terlebih dahulu.", icon=":material/key:")
        else:
            st.session_state["chat_history"].append({"role": "user", "content": user_query})
            with st.chat_message("user"):
                st.markdown(user_query)

            with st.chat_message("assistant"):
                with st.spinner("Mencari konteks materi dan menyusun jawaban..."):
                    try:
                        qa_res = answer_question(
                            api_key=api_key,
                            chunks=st.session_state.get("chunks", []),
                            question=user_query
                        )
                        ans_text = qa_res["answer"]
                        refs = qa_res.get("references", [])
                        st.markdown(ans_text)
                        if refs:
                            st.caption(":material/bookmark: Referensi Sumber: " + ", ".join(refs))
                        st.session_state["chat_history"].append({
                            "role": "assistant",
                            "content": ans_text,
                            "references": refs
                        })
                    except Exception as e:
                        st.error(f"Gagal menjawab pertanyaan: {e}")

# --- TAB 5: EXPORT PDF & WORD ---
with tab_export:
    with st.container(border=True):
        st.markdown("#### :material/ios_share: Unduh Paket Hasil Pembelajaran")
        st.caption("Ekspor ringkasan beserta soal kuis ke dalam dokumen rapi siap cetak atau dibagikan ke kelas.")

        opt_col1, opt_col2 = st.columns(2)
        with opt_col1:
            include_quiz = st.checkbox("Sertakan Soal Kuis Evaluasi", value=True)
        with opt_col2:
            include_answers = st.checkbox(
                "Sertakan Kunci Jawaban & Pembahasan",
                value=True,
                disabled=not include_quiz
            )

        doc_title = summary.get("title", source_name)
        safe_filename = "".join(c if c.isalnum() or c in (" ", "_", "-") else "_" for c in doc_title).strip()

        try:
            pdf_bytes = export_pdf(
                title=doc_title,
                summary=summary,
                quiz=quiz,
                include_quiz=include_quiz,
                include_answers=include_answers
            )
            docx_bytes = export_docx(
                title=doc_title,
                summary=summary,
                quiz=quiz,
                include_quiz=include_quiz,
                include_answers=include_answers
            )

            st.markdown("<div style='height: 8px;'></div>", unsafe_allow_html=True)
            dl1, dl2 = st.columns(2)
            with dl1:
                st.download_button(
                    label="Unduh Dokumen PDF (.pdf)",
                    icon=":material/picture_as_pdf:",
                    data=pdf_bytes,
                    file_name=f"StudIQ_{safe_filename}.pdf",
                    mime="application/pdf",
                    type="primary",
                    use_container_width=True
                )
            with dl2:
                st.download_button(
                    label="Unduh Dokumen Word (.docx)",
                    icon=":material/description:",
                    data=docx_bytes,
                    file_name=f"StudIQ_{safe_filename}.docx",
                    mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                    use_container_width=True
                )
        except Exception as e:
            st.error(f"Gagal menyiapkan file unduhan: {e}")
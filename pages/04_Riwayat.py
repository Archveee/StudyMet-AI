import sys
from pathlib import Path
import streamlit as st

SRC_DIR = Path(__file__).resolve().parents[1] / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from studiq.ui.styles import apply_custom_styles
from studiq.ui.sidebar import render_sidebar
from studiq.ui.components import render_empty_state
from studiq.repositories.history_repository import get_all_history, delete_history_item

st.set_page_config(page_title="Riwayat — StudIQ AI", page_icon=":material/school:", layout="wide")
apply_custom_styles("Riwayat")
render_sidebar()

history_list = get_all_history()

# Vibrant Header Banner
st.markdown(f"""
<div style="
    background: linear-gradient(125deg, rgba(99, 102, 241, 0.25) 0%, rgba(139, 92, 246, 0.18) 50%, rgba(6, 182, 212, 0.22) 100%);
    border: 1px solid rgba(129, 140, 248, 0.35);
    border-radius: 18px;
    padding: 22px 26px;
    margin-bottom: 20px;
    box-shadow: 0 10px 28px rgba(79, 70, 229, 0.18);
">
    <span style="
        background: rgba(56, 189, 248, 0.18);
        color: #7DD3FC;
        border: 1px solid rgba(56, 189, 248, 0.38);
        padding: 3px 11px;
        border-radius: 999px;
        font-size: 0.7rem;
        font-weight: 800;
        text-transform: uppercase;
        letter-spacing: 0.08em;
    ">Arsip Lokal SQLite • {len(history_list)} Materi Tersimpan</span>
    <h1 style="
        margin: 8px 0 4px 0;
        font-size: 1.9rem;
        font-weight: 800;
        background: linear-gradient(90deg, #FFFFFF 0%, #BAE6FD 60%, #DDD6FE 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    ">
        Riwayat Pembelajaran
    </h1>
    <p style="margin:0; color:#CBD5E1; font-size:0.92rem;">
        Buka kembali ringkasan, kuis, dan materi yang pernah Anda proses tanpa perlu mengunggah ulang.
    </p>
</div>
""", unsafe_allow_html=True)

if not history_list:
    render_empty_state(
        title="Riwayat Masih Kosong",
        description="Setiap materi PDF atau YouTube yang berhasil diproses akan otomatis tersimpan di sini agar dapat dipelajari ulang.",
        button_label="Proses Materi Pertama",
        target_page="pages/02_Materi_Baru.py"
    )
    st.stop()

for item in history_list:
    is_pdf = item["source_type"] == "pdf"
    badge_bg = "rgba(6, 182, 212, 0.2)" if is_pdf else "rgba(244, 63, 94, 0.2)"
    badge_color = "#67E8F9" if is_pdf else "#FDA4AF"
    badge_border = "rgba(34, 211, 238, 0.38)" if is_pdf else "rgba(251, 113, 133, 0.38)"

    if is_pdf:
        badge_icon = '<svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/></svg>'
        badge_text = "PDF"
    else:
        badge_icon = '<svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><polygon points="5 3 19 12 5 21 5 3"/></svg>'
        badge_text = "YOUTUBE"

    score_badge = ""
    if item["last_score"] is not None:
        score_badge = f"""
        <span style="
            background: rgba(245, 158, 11, 0.2);
            color: #FDE68A;
            border: 1px solid rgba(251, 191, 36, 0.42);
            padding: 2px 9px;
            border-radius: 999px;
            font-size: 0.72rem;
            font-weight: 700;
            display: inline-flex;
            align-items: center;
            gap: 4px;
        ">
            <svg width="11" height="11" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><circle cx="12" cy="8" r="7"/><polyline points="8.21 13.89 7 23 12 20 17 23 15.79 13.88"/></svg>
            Skor: {item['last_score']}/100
        </span>
        """

    with st.container(border=True):
        c1, c2, c3 = st.columns([4.2, 1.1, 0.9], vertical_alignment="center")
        with c1:
            st.markdown(f"""
            <div>
                <div style="display:flex; align-items:center; gap:8px; flex-wrap:wrap; margin-bottom:6px;">
                    <span style="
                        background: {badge_bg};
                        color: {badge_color};
                        border: 1px solid {badge_border};
                        padding: 2px 9px;
                        border-radius: 999px;
                        font-size: 0.7rem;
                        font-weight: 700;
                        display: inline-flex;
                        align-items: center;
                        gap: 4px;
                    ">{badge_icon} {badge_text}</span>
                    <span style="
                        background: rgba(168, 85, 247, 0.18);
                        color: #D8B4FE;
                        border: 1px solid rgba(192, 132, 252, 0.35);
                        padding: 2px 9px;
                        border-radius: 999px;
                        font-size: 0.7rem;
                        font-weight: 700;
                    ">{item['summary_style'].upper()}</span>
                    {score_badge}
                    <span style="color:#94A3B8; font-size:0.75rem;">• {item['created_at']}</span>
                </div>
                <div style="font-size:1.12rem; font-weight:700; color:#F8FAFC; margin-bottom:2px;">
                    {item['title']}
                </div>
                <div style="font-size:0.8rem; color:#94A3B8;">
                    Sumber: {item['source_name']}
                </div>
            </div>
            """, unsafe_allow_html=True)

        with c2:
            if st.button("Buka", icon=":material/auto_stories:", key=f"open_{item['doc_id']}", type="primary", use_container_width=True):
                st.session_state.update({
                    "doc_id": item["doc_id"],
                    "source_type": item["source_type"],
                    "source_name": item["source_name"],
                    "source_text": "Tersimpan dari riwayat",
                    "source_metadata": {"info": f"{item['source_type'].upper()} • Tersimpan"},
                    "summary": item["summary"],
                    "metrics": item["metrics"],
                    "quiz": item["quiz"],
                    "quiz_answers": {},
                    "quiz_submitted": False,
                    "quiz_score": item["last_score"],
                    "chat_history": [],
                    "chunks": item["chunks"]
                })
                st.switch_page("pages/03_Ruang_Belajar.py")

        with c3:
            if st.button("Hapus", icon=":material/delete:", key=f"del_{item['doc_id']}", use_container_width=True):
                delete_history_item(item["doc_id"])
                st.rerun()
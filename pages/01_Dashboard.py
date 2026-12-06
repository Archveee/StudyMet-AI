import sys
from pathlib import Path
import streamlit as st

SRC_DIR = Path(__file__).resolve().parents[1] / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from studiq.ui.styles import apply_custom_styles
from studiq.ui.sidebar import render_sidebar
from studiq.ui.components import render_empty_state
from studiq.repositories.history_repository import get_all_history

st.set_page_config(page_title="Dashboard — StudIQ AI", page_icon=":material/school:", layout="wide")
apply_custom_styles("Dashboard")
render_sidebar()

role_mode = st.session_state.get("role_mode", "Mahasiswa")
history_count = len(get_all_history())

# Hero Banner Vibrant Aurora
st.markdown(f"""
<div style="
    background: linear-gradient(125deg, rgba(99, 102, 241, 0.35) 0%, rgba(139, 92, 246, 0.25) 45%, rgba(6, 182, 212, 0.28) 100%);
    border: 1px solid rgba(129, 140, 248, 0.38);
    border-radius: 20px;
    padding: 28px 32px;
    margin-bottom: 24px;
    box-shadow: 0 12px 32px rgba(79, 70, 229, 0.22);
    position: relative;
    overflow: hidden;
">
    <div style="display:flex; align-items:center; gap:10px; margin-bottom:10px;">
        <span style="
            background: linear-gradient(135deg, rgba(245, 158, 11, 0.25), rgba(236, 72, 153, 0.25));
            color: #FDE68A;
            border: 1px solid rgba(251, 191, 36, 0.45);
            padding: 3px 12px;
            border-radius: 999px;
            font-size: 0.72rem;
            font-weight: 800;
            letter-spacing: 0.06em;
        ">MODE {role_mode.upper()}</span>
        <span style="
            background: rgba(56, 189, 248, 0.16);
            color: #7DD3FC;
            border: 1px solid rgba(56, 189, 248, 0.3);
            padding: 3px 11px;
            border-radius: 999px;
            font-size: 0.74rem;
            font-weight: 600;
        ">{history_count} Materi Tersimpan di Arsip</span>
    </div>
    <h1 style="
        margin:0;
        font-size:2.05rem;
        font-weight:800;
        background: linear-gradient(90deg, #FFFFFF 0%, #BAE6FD 55%, #DDD6FE 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        letter-spacing:-0.02em;
    ">
        Selamat Datang di StudIQ AI
    </h1>
    <p style="margin:8px 0 0 0; color:#E2E8F0; font-size:0.96rem; max-width:680px; line-height:1.55;">
        Ubah modul PDF dan video kuliah YouTube menjadi ringkasan terstruktur, kuis evaluasi otomatis, serta ruang tanya jawab interaktif berbasis AI.
    </p>
</div>
""", unsafe_allow_html=True)

# Kartu Metrik Utama (Otomatis Cyan, Purple, Emerald)
col1, col2, col3 = st.columns(3)
with col1:
    active_doc = st.session_state.get("source_name") or "Belum ada"
    short_doc = active_doc if len(active_doc) <= 22 else active_doc[:20] + "..."
    st.metric("Materi Aktif", short_doc)
with col2:
    reduction = st.session_state.get("metrics", {}).get("reduction_percentage", 0)
    st.metric("Efisiensi Reduksi Teks", f"{reduction}%")
with col3:
    score = st.session_state.get("quiz_score")
    st.metric("Skor Kuis Terakhir", f"{score}/100" if score is not None else "—")

st.markdown("<div style='height: 14px;'></div>", unsafe_allow_html=True)

if not st.session_state.get("source_text"):
    render_empty_state(
        title="Belum Ada Materi Aktif Saat Ini",
        description="Unggah file PDF modul kuliah atau tempel tautan video YouTube untuk memulai sesi belajar cerdas dengan ringkasan, kuis, dan Q&A.",
        button_label="Tambahkan Materi Baru",
        target_page="pages/02_Materi_Baru.py"
    )
else:
    st.markdown(f"""
    <div class="card-box" style="border-left: 5px solid #10B981;">
        <div style="font-size:0.75rem; font-weight:700; color:#6EE7B7; text-transform:uppercase; letter-spacing:0.06em;">
            ● Sesi Belajar Aktif
        </div>
        <h3 style="margin:4px 0 6px 0; color:#F8FAFC !important;">{st.session_state['source_name']}</h3>
        <p style="margin:0; font-size:0.88rem;">
            Materi sudah siap dipelajari di Ruang Belajar lengkap dengan ringkasan, kuis interaktif, dan asisten tanya jawab.
        </p>
    </div>
    """, unsafe_allow_html=True)

    c1, c2 = st.columns(2)
    with c1:
        if st.button("Lanjut ke Ruang Belajar", icon=":material/auto_stories:", type="primary", use_container_width=True):
            st.switch_page("pages/03_Ruang_Belajar.py")
    with c2:
        if st.button("Proses Materi Baru Lainnya", icon=":material/add_circle:", use_container_width=True):
            st.switch_page("pages/02_Materi_Baru.py")
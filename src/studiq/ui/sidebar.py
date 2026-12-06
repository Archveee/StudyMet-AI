import streamlit as st

def render_sidebar():
    with st.sidebar:
        # 1. Brand Header Card dengan Ikon SVG Toga Akademik
        st.markdown("""
        <div class="sidebar-brand">
            <div class="sidebar-brand-row">
                <div class="sidebar-logo-wrap">
                    <div class="sidebar-logo-icon">
                        <svg width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="#F8FAFC" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                            <path d="M22 10v6M2 10l10-5 10 5-10 5z"/>
                            <path d="M6 12v5c3 3 9 3 12 0v-5"/>
                        </svg>
                    </div>
                    <div>
                        <div class="sidebar-brand-title">StudIQ AI</div>
                        <div class="sidebar-brand-sub">Smart Academic Workspace</div>
                    </div>
                </div>
                <span class="sidebar-badge">AI</span>
            </div>
        </div>
        """, unsafe_allow_html=True)

        # 2. Navigasi Workspace dengan Material Icons
        st.markdown('<div class="sidebar-section-title">Workspace</div>', unsafe_allow_html=True)
        st.page_link("pages/01_Dashboard.py", label="Dashboard", icon=":material/dashboard:")
        st.page_link("pages/02_Materi_Baru.py", label="Materi Baru", icon=":material/add_circle:")
        st.page_link("pages/03_Ruang_Belajar.py", label="Ruang Belajar", icon=":material/auto_stories:")
        st.page_link("pages/04_Riwayat.py", label="Riwayat", icon=":material/history:")

        # 3. Konfigurasi AI
        st.markdown('<div class="sidebar-section-title">Konfigurasi AI</div>', unsafe_allow_html=True)

        default_key = ""
        try:
            default_key = st.secrets.get("GEMINI_API_KEY", "")
        except Exception:
            pass

        api_key = st.text_input(
            "Gemini API Key",
            value=st.session_state.get("api_key", default_key),
            type="password",
            placeholder="AIzaSy...",
            help="Dapatkan API Key gratis di Google AI Studio"
        )
        st.session_state["api_key"] = api_key

        if api_key and api_key.strip():
            st.markdown("""
            <div class="status-pill status-ready">
                <span class="status-dot" style="background:#10B981;"></span>
                <span>API Key Terhubung • Siap</span>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown("""
            <div class="status-pill status-warn">
                <span class="status-dot" style="background:#F59E0B;"></span>
                <span>Masukkan API Key untuk mulai</span>
            </div>
            """, unsafe_allow_html=True)

        col_role, col_speed = st.columns([1.2, 1])
        with col_role:
            role_mode = st.selectbox(
                "Peran",
                options=["Mahasiswa", "Dosen"],
                index=0 if st.session_state.get("role_mode", "Mahasiswa") == "Mahasiswa" else 1
            )
            st.session_state["role_mode"] = role_mode

        with col_speed:
            reading_speed = st.number_input(
                "Kata / Mnt",
                min_value=100,
                max_value=500,
                value=st.session_state.get("reading_speed", 200),
                step=25
            )
            st.session_state["reading_speed"] = reading_speed
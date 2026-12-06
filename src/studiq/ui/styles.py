import streamlit as st

def apply_custom_styles(active_page: str = ""):
    st.markdown(f"""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

        @keyframes fadeInUp {{
            0% {{ opacity: 0; transform: translateY(14px); }}
            100% {{ opacity: 1; transform: translateY(0); }}
        }}

        @keyframes fadeIn {{
            0% {{ opacity: 0; }}
            100% {{ opacity: 1; }}
        }}

        @keyframes pulseGlow {{
            0%, 100% {{ opacity: 1; transform: scale(1); }}
            50% {{ opacity: 0.45; transform: scale(0.85); }}
        }}

        html, body, [class*="css"] {{
            font-family: 'Plus Jakarta Sans', sans-serif;
        }}

        /* Latar belakang utama dengan pendaran cahaya Aurora (Indigo, Cyan, Violet) */
        .stApp {{
            background-color: #090D1A;
            background-image:
                radial-gradient(at 12% 8%, rgba(99, 102, 241, 0.18) 0px, transparent 48%),
                radial-gradient(at 88% 12%, rgba(6, 182, 212, 0.16) 0px, transparent 45%),
                radial-gradient(at 78% 85%, rgba(236, 72, 153, 0.12) 0px, transparent 45%),
                radial-gradient(at 18% 88%, rgba(16, 185, 129, 0.12) 0px, transparent 45%);
            color: #F8FAFC;
        }}

        /* Animasi halaman utama & tab */
        section[data-testid="stMain"] .block-container {{
            animation: fadeInUp 0.45s cubic-bezier(0.22, 1, 0.36, 1) forwards;
            padding-top: 1.8rem;
        }}
        div[data-baseweb="tab-panel"] {{
            animation: fadeIn 0.35s ease-in-out;
        }}

        /* =========================================
           VIBRANT MODERN SIDEBAR
           ========================================= */
        section[data-testid="stSidebar"] {{
            background: linear-gradient(180deg, #111832 0%, #0B1022 55%, #12152E 100%);
            border-right: 1px solid rgba(139, 92, 246, 0.22);
        }}
        section[data-testid="stSidebar"] > div:first-child {{
            overflow-y: auto;
            scrollbar-width: none;
        }}
        section[data-testid="stSidebar"] > div:first-child::-webkit-scrollbar {{
            display: none;
        }}
        [data-testid="stSidebarUserContent"] {{
            padding: 1.1rem 1rem 1rem 1rem !important;
        }}

        /* Brand Header Card dengan Gradasi Indigo -> Cyan */
        .sidebar-brand {{
            background: linear-gradient(135deg, rgba(99, 102, 241, 0.32) 0%, rgba(139, 92, 246, 0.22) 50%, rgba(6, 182, 212, 0.24) 100%);
            border: 1px solid rgba(129, 140, 248, 0.4);
            border-radius: 16px;
            padding: 14px 15px;
            margin-bottom: 14px;
            box-shadow: 0 8px 24px rgba(79, 70, 229, 0.22);
            position: relative;
            overflow: hidden;
        }}
        .sidebar-brand::before {{
            content: "";
            position: absolute;
            top: 0; left: 0; right: 0;
            height: 3px;
            background: linear-gradient(90deg, #06B6D4, #8B5CF6, #EC4899, #F59E0B);
        }}
        .sidebar-brand-row {{
            display: flex;
            align-items: center;
            justify-content: space-between;
        }}
        .sidebar-logo-wrap {{
            display: flex;
            align-items: center;
            gap: 10px;
        }}
        .sidebar-logo-icon {{
            width: 36px;
            height: 36px;
            border-radius: 11px;
            background: linear-gradient(135deg, #6366F1 0%, #06B6D4 100%);
            display: flex;
            align-items: center;
            justify-content: center;
            box-shadow: 0 4px 12px rgba(6, 182, 212, 0.4);
        }}
        .sidebar-brand-title {{
            font-size: 1.16rem;
            font-weight: 800;
            background: linear-gradient(90deg, #FFFFFF 0%, #A5F3FC 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            letter-spacing: -0.02em;
            line-height: 1.15;
        }}
        .sidebar-brand-sub {{
            font-size: 0.72rem;
            color: #CBD5E1;
            margin-top: 2px;
        }}
        .sidebar-badge {{
            font-size: 0.62rem;
            font-weight: 800;
            padding: 3px 9px;
            border-radius: 999px;
            background: linear-gradient(135deg, rgba(245, 158, 11, 0.25), rgba(236, 72, 153, 0.25));
            color: #FCD34D;
            border: 1px solid rgba(251, 191, 36, 0.45);
            letter-spacing: 0.05em;
        }}

        /* Section Title */
        .sidebar-section-title {{
            font-size: 0.68rem;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.1em;
            color: #818CF8;
            margin: 14px 0 6px 4px;
            display: flex;
            align-items: center;
            gap: 8px;
        }}
        .sidebar-section-title::after {{
            content: "";
            flex: 1;
            height: 1px;
            background: linear-gradient(90deg, rgba(129, 140, 248, 0.35), transparent);
        }}

        /* Navigasi Menu Pill */
        [data-testid="stSidebar"] a[data-testid="stPageLink-NavLink"] {{
            border-radius: 11px !important;
            padding: 0.52rem 0.8rem !important;
            margin: 2px 0 !important;
            transition: all 0.22s cubic-bezier(0.22, 1, 0.36, 1) !important;
            border: 1px solid transparent !important;
            background-color: transparent !important;
        }}
        [data-testid="stSidebar"] a[data-testid="stPageLink-NavLink"] p {{
            color: #CBD5E1 !important;
            font-size: 0.88rem !important;
            font-weight: 500 !important;
        }}
        [data-testid="stSidebar"] a[data-testid="stPageLink-NavLink"]:hover {{
            background: linear-gradient(90deg, rgba(99, 102, 241, 0.22), rgba(6, 182, 212, 0.12)) !important;
            border-color: rgba(129, 140, 248, 0.4) !important;
            transform: translateX(4px);
        }}
        [data-testid="stSidebar"] a[data-testid="stPageLink-NavLink"]:hover p {{
            color: #FFFFFF !important;
        }}

        /* Sorotan Halaman Aktif dengan Gradasi Cerah */
        [data-testid="stSidebar"] a[data-testid="stPageLink-NavLink"][href*="{active_page}"] {{
            background: linear-gradient(90deg, rgba(99, 102, 241, 0.38) 0%, rgba(6, 182, 212, 0.18) 100%) !important;
            border: 1px solid rgba(56, 189, 248, 0.5) !important;
            border-left: 4px solid #38BDF8 !important;
            box-shadow: 0 4px 16px rgba(56, 189, 248, 0.18) !important;
        }}
        [data-testid="stSidebar"] a[data-testid="stPageLink-NavLink"][href*="{active_page}"] p {{
            color: #FFFFFF !important;
            font-weight: 700 !important;
        }}

        /* Status Pill AI */
        .status-pill {{
            display: flex;
            align-items: center;
            gap: 8px;
            font-size: 0.74rem;
            font-weight: 600;
            padding: 7px 11px;
            border-radius: 10px;
            margin: 6px 0 10px 0;
        }}
        .status-ready {{
            background: rgba(16, 185, 129, 0.14);
            border: 1px solid rgba(52, 211, 153, 0.35);
            color: #6EE7B7;
        }}
        .status-warn {{
            background: rgba(245, 158, 11, 0.14);
            border: 1px solid rgba(251, 191, 36, 0.35);
            color: #FCD34D;
        }}
        .status-dot {{
            width: 7px;
            height: 7px;
            border-radius: 50%;
            flex-shrink: 0;
            animation: pulseGlow 2s infinite;
        }}

        /* Input Widget di Sidebar */
        [data-testid="stSidebar"] .stTextInput,
        [data-testid="stSidebar"] .stSelectbox,
        [data-testid="stSidebar"] .stNumberInput {{
            margin-bottom: 4px !important;
        }}
        [data-testid="stSidebar"] label p {{
            font-size: 0.76rem !important;
            color: #A5B4FC !important;
            font-weight: 600 !important;
            margin-bottom: 3px !important;
        }}
        [data-testid="stSidebar"] input,
        [data-testid="stSidebar"] div[data-baseweb="select"] > div {{
            background-color: rgba(15, 23, 42, 0.9) !important;
            color: #F8FAFC !important;
            border: 1px solid rgba(129, 140, 248, 0.28) !important;
            border-radius: 10px !important;
            font-size: 0.84rem !important;
        }}
        [data-testid="stSidebar"] input:focus {{
            border-color: #38BDF8 !important;
            box-shadow: 0 0 0 2px rgba(56, 189, 248, 0.25) !important;
        }}
        [data-testid="stSidebar"] [data-testid="stNumberInputStepDown"],
        [data-testid="stSidebar"] [data-testid="stNumberInputStepUp"] {{
            display: none !important;
        }}

        /* =========================================
           VIBRANT BUTTONS, TABS & MULTI-COLOR CARDS
           ========================================= */
        /* Tombol Utama: Gradasi Electric Indigo -> Cyan */
        .stButton > button[kind="primary"],
        .stDownloadButton > button[kind="primary"],
        .stFormSubmitButton > button[kind="primary"] {{
            background: linear-gradient(135deg, #6366F1 0%, #3B82F6 50%, #06B6D4 100%) !important;
            border: 1px solid rgba(165, 243, 252, 0.35) !important;
            color: #FFFFFF !important;
            border-radius: 12px !important;
            font-weight: 700 !important;
            transition: all 0.25s cubic-bezier(0.22, 1, 0.36, 1) !important;
            box-shadow: 0 4px 16px rgba(79, 70, 229, 0.38) !important;
        }}
        .stButton > button[kind="primary"]:hover,
        .stDownloadButton > button[kind="primary"]:hover,
        .stFormSubmitButton > button[kind="primary"]:hover {{
            background: linear-gradient(135deg, #4F46E5 0%, #2563EB 50%, #0891B2 100%) !important;
            transform: translateY(-2px);
            box-shadow: 0 8px 24px rgba(6, 182, 212, 0.45) !important;
        }}

        /* Tombol Sekunder */
        .stButton > button[kind="secondary"],
        .stDownloadButton > button[kind="secondary"] {{
            background: rgba(30, 41, 59, 0.75) !important;
            border: 1px solid rgba(129, 140, 248, 0.3) !important;
            color: #E2E8F0 !important;
            border-radius: 12px !important;
            transition: all 0.25s ease !important;
        }}
        .stButton > button[kind="secondary"]:hover,
        .stDownloadButton > button[kind="secondary"]:hover {{
            border-color: #38BDF8 !important;
            color: #38BDF8 !important;
            background: rgba(56, 189, 248, 0.1) !important;
            transform: translateY(-2px);
        }}

        /* Tab Navigasi Berwarna */
        button[data-baseweb="tab"] {{
            color: #94A3B8 !important;
            font-weight: 600 !important;
            transition: color 0.2s ease !important;
        }}
        button[data-baseweb="tab"][aria-selected="true"] {{
            color: #38BDF8 !important;
            font-weight: 700 !important;
        }}
        div[data-baseweb="tab-highlight"] {{
            background: linear-gradient(90deg, #6366F1, #06B6D4) !important;
            height: 3px !important;
            border-radius: 999px !important;
        }}

        /* Kartu Metrik dengan Warna Berbeda Tiap Kolom! */
        div[data-testid="stMetric"] {{
            background: linear-gradient(145deg, rgba(30, 41, 59, 0.85) 0%, rgba(15, 23, 42, 0.95) 100%);
            padding: 18px;
            border-radius: 15px;
            border: 1px solid rgba(148, 163, 184, 0.16);
            box-shadow: 0 6px 18px rgba(0, 0, 0, 0.26);
            transition: transform 0.25s ease, box-shadow 0.25s ease, border-color 0.25s ease;
        }}
        div[data-testid="stMetric"]:hover {{
            transform: translateY(-4px);
            box-shadow: 0 12px 28px rgba(99, 102, 241, 0.22);
        }}
        div[data-testid="column"]:nth-child(1) div[data-testid="stMetric"] {{
            border-left: 5px solid #38BDF8; /* Electric Cyan */
        }}
        div[data-testid="column"]:nth-child(2) div[data-testid="stMetric"] {{
            border-left: 5px solid #A855F7; /* Vibrant Purple */
        }}
        div[data-testid="column"]:nth-child(3) div[data-testid="stMetric"] {{
            border-left: 5px solid #10B981; /* Emerald Green */
        }}
        div[data-testid="column"]:nth-child(4) div[data-testid="stMetric"] {{
            border-left: 5px solid #F59E0B; /* Warm Amber */
        }}

        /* Container & Card Box */
        div[data-testid="stVerticalBlockBorderWrapper"] {{
            background: rgba(19, 28, 49, 0.72);
            border-color: rgba(129, 140, 248, 0.2) !important;
            border-radius: 15px !important;
        }}

        .card-box {{
            background: linear-gradient(145deg, rgba(30, 41, 59, 0.8) 0%, rgba(15, 23, 42, 0.92) 100%);
            color: #F8FAFC;
            padding: 20px;
            border-radius: 15px;
            border: 1px solid rgba(129, 140, 248, 0.2);
            box-shadow: 0 6px 18px rgba(0, 0, 0, 0.24);
            margin-bottom: 16px;
            transition: transform 0.25s ease, box-shadow 0.25s ease, border-color 0.25s ease;
        }}
        .card-box:hover {{
            transform: translateY(-3px);
            border-color: rgba(56, 189, 248, 0.45);
            box-shadow: 0 12px 26px rgba(6, 182, 212, 0.16);
        }}
        .card-box h3, .card-box h4 {{
            color: #7DD3FC !important;
        }}
        .card-box p {{
            color: #CBD5E1 !important;
        }}
    </style>
    """, unsafe_allow_html=True)
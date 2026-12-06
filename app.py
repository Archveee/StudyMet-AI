import sys
from pathlib import Path
import streamlit as st

ROOT_DIR = Path(__file__).parent
SRC_DIR = ROOT_DIR / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from studiq.ui.styles import apply_custom_styles
from studiq.ui.sidebar import render_sidebar

st.set_page_config(
    page_title="StudIQ AI — Smart Learning Workspace",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

DEFAULT_STATE = {
    "api_key": "",
    "role_mode": "Mahasiswa",
    "reading_speed": 200,
    "source_type": None,
    "source_name": None,
    "source_text": None,
    "source_metadata": {},
    "summary": None,
    "metrics": {},
    "quiz": None,
    "quiz_answers": {},
    "quiz_submitted": False,
    "quiz_score": None,
    "chat_history": [],
    "chunks": []
}

for key, value in DEFAULT_STATE.items():
    if key not in st.session_state:
        st.session_state[key] = value.copy() if isinstance(value, (dict, list)) else value

apply_custom_styles()
render_sidebar()

st.switch_page("pages/01_Dashboard.py")
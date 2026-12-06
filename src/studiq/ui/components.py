import streamlit as st

def render_empty_state(title: str, description: str, button_label: str, target_page: str):
    st.markdown(f"""
    <div style="
        background: linear-gradient(180deg, rgba(30, 41, 59, 0.55) 0%, rgba(15, 23, 42, 0.85) 100%);
        border: 1.5px dashed rgba(148, 163, 184, 0.25);
        border-radius: 18px;
        padding: 44px 28px;
        text-align: center;
        margin: 12px 0 18px 0;
    ">
        <div style="
            width: 54px; height: 54px;
            margin: 0 auto 14px auto;
            border-radius: 14px;
            background: rgba(79, 124, 120, 0.18);
            border: 1px solid rgba(94, 234, 212, 0.28);
            display: flex; align-items: center; justify-content: center;
        ">
            <svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="#E8B86D" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/>
                <polyline points="14 2 14 8 20 8"/>
                <line x1="12" y1="18" x2="12" y2="12"/>
                <line x1="9" y1="15" x2="15" y2="15"/>
            </svg>
        </div>
        <h3 style="margin:0 0 8px 0; color:#F8FAFC; font-size:1.25rem; font-weight:700;">{title}</h3>
        <p style="margin:0 auto; color:#94A3B8; font-size:0.9rem; max-width:520px; line-height:1.55;">
            {description}
        </p>
    </div>
    """, unsafe_allow_html=True)

    col_left, col_mid, col_right = st.columns([1.2, 1.4, 1.2])
    with col_mid:
        if st.button(button_label, icon=":material/add_circle:", type="primary", use_container_width=True):
            st.switch_page(target_page)
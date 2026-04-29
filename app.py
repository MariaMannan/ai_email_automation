"""
AI Customer Support Assistant — Main Streamlit Application
A production-ready email response generation system powered by Google Gemini.
"""

import streamlit as st
import time
import base64
import os
from ai_engine import generate_email_response, get_model_info, check_api_availability
from utils import (
    copy_to_clipboard,
    validate_email_input,
    get_example_email,
    get_stats,
)

# ─── Page Configuration ───────────────────────────────────────────────────────
st.set_page_config(
    page_title="SupportAI — Smart Email Replies",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="collapsed",
)


# ─── Premium CSS ──────────────────────────────────────────────────────────────
# def get_base64_of_bin_file(bin_file):
#     with open(bin_file, "rb") as f:
#         data = f.read()
#     return base64.b64encode(data).decode()


# bg_img_path = "img/background.avif"
# if os.path.exists(bg_img_path):
#     bg_base64 = get_base64_of_bin_file(bg_img_path)
#     st.markdown(
#         f"""
#     <style>
#     .stApp {{
#         background: url("data:image/webp;base64,{{bg_base64}}") no-repeat center center fixed !important;
#         background-size: cover !important;
#     }}
#     </style>
#     """,
#         unsafe_allow_html=True,
#     )

st.markdown(
    """
<style>
/* ── Import premium font ─────────────────────────────────── */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

/* ── Global Reset ────────────────────────────────────────── */
*, *::before, *::after { font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif !important; }

.stApp {
    background: linear-gradient(135deg, #3b1c32 0%, #1a0f1c 100%);
}

/* Remove default Streamlit padding bloat */
.block-container {
    padding-top: 2rem !important;
    padding-bottom: 2rem !important;
    max-width: 1100px !important;
}

/* Hide hamburger menu & footer */
#MainMenu, footer, header { visibility: hidden; }

/* ── Animated gradient background accent ─────────────────── */
.hero-section {
    text-align: center;
    padding: 3rem 1rem 2rem;
    position: relative;
}

.hero-badge {
    display: inline-block;
    padding: 6px 16px;
    background: rgba(99, 102, 241, 0.15);
    border: 1px solid rgba(99, 102, 241, 0.3);
    border-radius: 100px;
    color: #818cf8;
    font-size: 0.75rem;
    font-weight: 600;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    margin-bottom: 1.2rem;
    animation: fadeInDown 0.6s ease-out;
}

.hero-title {
    font-size: 2.8rem;
    font-weight: 800;
    letter-spacing: -0.03em;
    line-height: 1.15;
    margin-bottom: 0.6rem;
    background: linear-gradient(135deg, #ffffff 0%, #c7d2fe 40%, #818cf8 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    animation: fadeInUp 0.5s ease-out;
}

.hero-sub {
    font-size: 1.05rem;
    color: #64748b;
    font-weight: 400;
    max-width: 500px;
    margin: 0 auto;
    animation: fadeInUp 0.7s ease-out;
}

/* ── Status pill ─────────────────────────────────────────── */
.status-row {
    display: flex;
    justify-content: center;
    gap: 12px;
    margin-top: 1.5rem;
    animation: fadeInUp 0.8s ease-out;
}

.status-pill {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    padding: 6px 14px;
    border-radius: 100px;
    font-size: 0.78rem;
    font-weight: 500;
}

.pill-active {
    background: rgba(34, 197, 94, 0.1);
    border: 1px solid rgba(34, 197, 94, 0.25);
    color: #4ade80;
}

.pill-model {
    background: rgba(99, 102, 241, 0.1);
    border: 1px solid rgba(99, 102, 241, 0.25);
    color: #a5b4fc;
}

/* ── Glass Card ──────────────────────────────────────────── */
.glass-card {
    background: rgba(255, 255, 255, 0.03);
    border: 1px solid rgba(255, 255, 255, 0.06);
    border-radius: 16px;
    padding: 1.8rem;
    margin-bottom: 1rem;
    transition: border-color 0.3s ease;
}
.glass-card:hover {
    border-color: rgba(99, 102, 241, 0.2);
}

.card-label {
    font-size: 0.7rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.1em;
    color: #6366f1;
    margin-bottom: 0.8rem;
}

/* ── Response display ────────────────────────────────────── */
.response-card {
    background: linear-gradient(135deg, rgba(99, 102, 241, 0.06) 0%, rgba(139, 92, 246, 0.04) 100%);
    border: 1px solid rgba(99, 102, 241, 0.15);
    border-radius: 16px;
    padding: 2rem;
    color: #e2e8f0;
    line-height: 1.8;
    font-size: 0.95rem;
    white-space: pre-wrap;
    animation: fadeInUp 0.5s ease-out;
}

/* ── Stats grid ──────────────────────────────────────────── */
.stats-grid {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 12px;
    margin-top: 1rem;
}
.stat-card {
    background: rgba(255, 255, 255, 0.03);
    border: 1px solid rgba(255, 255, 255, 0.06);
    border-radius: 12px;
    padding: 1rem;
    text-align: center;
}
.stat-num {
    font-size: 1.5rem;
    font-weight: 700;
    color: #818cf8;
}
.stat-lbl {
    font-size: 0.68rem;
    font-weight: 500;
    color: #64748b;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    margin-top: 2px;
}

/* ── Divider ─────────────────────────────────────────────── */
.sep {
    height: 1px;
    background: linear-gradient(90deg, transparent, rgba(99, 102, 241, 0.2), transparent);
    margin: 2rem 0;
    border: none;
}

/* ── Footer ──────────────────────────────────────────────── */
.footer-text {
    text-align: center;
    color: #334155;
    font-size: 0.75rem;
    padding: 2rem 0 1rem;
    letter-spacing: 0.02em;
}
.footer-text span { color: #6366f1; }

/* ── Streamlit widget overrides ──────────────────────────── */
.stTextArea textarea {
    background: rgba(255, 255, 255, 0.04) !important;
    border: 1px solid rgba(255, 255, 255, 0.08) !important;
    border-radius: 12px !important;
    color: #e2e8f0 !important;
    font-size: 0.9rem !important;
    line-height: 1.6 !important;
    padding: 1rem !important;
    transition: border-color 0.3s ease !important;
}
.stTextArea textarea:focus {
    border-color: rgba(99, 102, 241, 0.5) !important;
    box-shadow: 0 0 0 3px rgba(99, 102, 241, 0.1) !important;
}

.stSelectbox > div > div {
    background: rgba(255, 255, 255, 0.04) !important;
    border: 1px solid rgba(255, 255, 255, 0.08) !important;
    border-radius: 10px !important;
    color: #e2e8f0 !important;
}

div[data-testid="stFileUploader"] {
    background: rgba(255, 255, 255, 0.02) !important;
    border: 1px dashed rgba(255, 255, 255, 0.1) !important;
    border-radius: 12px !important;
    padding: 1rem !important;
}

/* Primary button */
.stButton > button[kind="primary"] {
    background: linear-gradient(135deg, #6366f1 0%, #8b5cf6 100%) !important;
    border: none !important;
    border-radius: 12px !important;
    padding: 0.75rem 2rem !important;
    font-weight: 600 !important;
    font-size: 0.95rem !important;
    letter-spacing: 0.01em !important;
    transition: all 0.3s ease !important;
    box-shadow: 0 4px 15px rgba(99, 102, 241, 0.3) !important;
}
.stButton > button[kind="primary"]:hover {
    transform: translateY(-1px) !important;
    box-shadow: 0 8px 25px rgba(99, 102, 241, 0.4) !important;
}

/* Secondary buttons */
.stButton > button:not([kind="primary"]) {
    background: rgba(255, 255, 255, 0.04) !important;
    border: 1px solid rgba(255, 255, 255, 0.1) !important;
    border-radius: 10px !important;
    color: #c7d2fe !important;
    font-weight: 500 !important;
    transition: all 0.2s ease !important;
}
.stButton > button:not([kind="primary"]):hover {
    background: rgba(99, 102, 241, 0.1) !important;
    border-color: rgba(99, 102, 241, 0.3) !important;
}

/* Download button */
.stDownloadButton > button {
    background: rgba(255, 255, 255, 0.04) !important;
    border: 1px solid rgba(255, 255, 255, 0.1) !important;
    border-radius: 10px !important;
    color: #c7d2fe !important;
    font-weight: 500 !important;
    transition: all 0.2s ease !important;
}
.stDownloadButton > button:hover {
    background: rgba(99, 102, 241, 0.1) !important;
    border-color: rgba(99, 102, 241, 0.3) !important;
}

/* Radio buttons */
.stRadio > div { gap: 0.5rem; }
.stRadio label {
    background: rgba(255, 255, 255, 0.03) !important;
    border: 1px solid rgba(255, 255, 255, 0.06) !important;
    border-radius: 8px !important;
    padding: 8px 16px !important;
    transition: all 0.2s ease !important;
}

/* Metric cards */
[data-testid="stMetricValue"] {
    font-size: 1.4rem !important;
    color: #818cf8 !important;
}
[data-testid="stMetricLabel"] {
    color: #64748b !important;
    font-size: 0.72rem !important;
    text-transform: uppercase !important;
    letter-spacing: 0.08em !important;
}

/* Hide metric deltas arrow */
[data-testid="stMetricDelta"] { display: none; }

/* Tab styling */
.stTabs [data-baseweb="tab-list"] {
    gap: 4px;
    background: rgba(255, 255, 255, 0.02);
    border-radius: 12px;
    padding: 4px;
}
.stTabs [data-baseweb="tab"] {
    border-radius: 8px !important;
    color: #94a3b8 !important;
    font-weight: 500 !important;
    padding: 8px 20px !important;
}
.stTabs [aria-selected="true"] {
    background: rgba(99, 102, 241, 0.15) !important;
    color: #c7d2fe !important;
}

/* Labels */
.stSelectbox label, .stTextArea label, .stFileUploader label {
    color: #94a3b8 !important;
    font-weight: 500 !important;
    font-size: 0.82rem !important;
}

/* Animations */
@keyframes fadeInUp {
    from { opacity: 0; transform: translateY(12px); }
    to { opacity: 1; transform: translateY(0); }
}
@keyframes fadeInDown {
    from { opacity: 0; transform: translateY(-8px); }
    to { opacity: 1; transform: translateY(0); }
}
@keyframes pulse {
    0%, 100% { opacity: 1; }
    50% { opacity: 0.6; }
}

/* Spinner override */
.stSpinner > div { color: #818cf8 !important; }

/* Sidebar */
[data-testid="stSidebar"] {
    background: #0f0f18 !important;
    border-right: 1px solid rgba(255,255,255,0.04) !important;
}
</style>
""",
    unsafe_allow_html=True,
)


# ─── Hero Section ─────────────────────────────────────────────────────────────
api_status = check_api_availability()
model_info = get_model_info("Gemini")

st.markdown(
    """
<div class="hero-section">
    <div class="hero-badge">⚡ AI-Powered Support</div>
    <div class="hero-title">Smart Email Replies</div>
    <div class="hero-sub">Generate professional customer responses instantly with Gemini AI</div>
""",
    unsafe_allow_html=True,
)

# Status pills
gemini_status = "pill-active" if api_status["gemini_available"] else ""
status_icon = "🟢" if api_status["gemini_available"] else "🔴"
status_text = "Connected" if api_status["gemini_available"] else "Not Connected"

st.markdown(
    f"""
    <div class="status-row">
        <div class="status-pill {gemini_status}">{status_icon} Gemini {status_text}</div>
        <div class="status-pill pill-model">✦ {model_info['model']}</div>
    </div>
</div>
""",
    unsafe_allow_html=True,
)

st.markdown('<div class="sep"></div>', unsafe_allow_html=True)


# ─── Main Content: Two-Column Layout ─────────────────────────────────────────
col_left, col_spacer, col_right = st.columns([5, 0.5, 5])

# ── LEFT COLUMN: Input ────────────────────────────────────────────────────────
with col_left:
    st.markdown(
        '<div class="card-label">📨 Customer Email</div>', unsafe_allow_html=True
    )

    # Input tabs
    tab_paste, tab_upload = st.tabs(["Paste Text", "Upload File"])

    with tab_paste:
        c1, c2 = st.columns([1, 1])
        with c1:
            if st.button("Load Example", key="example_btn", use_container_width=True):
                st.session_state.email_input = get_example_email()
                st.rerun()
        with c2:
            if st.button("Clear", key="clear_btn", use_container_width=True):
                st.session_state.email_input = ""
                st.rerun()

        email_input = st.text_area(
            "Paste email content",
            height=200,
            placeholder="Paste the customer's email here…",
            key="email_input",
            label_visibility="collapsed",
        )

    with tab_upload:
        uploaded_file = st.file_uploader(
            "Drop a .txt file",
            type=["txt"],
            label_visibility="collapsed",
        )
        email_input_upload = ""
        if uploaded_file is not None:
            email_input_upload = uploaded_file.read().decode("utf-8")
            email_input = email_input_upload

    # Config row
    st.markdown(
        '<div class="card-label" style="margin-top:1.2rem;">⚙️ Configuration</div>',
        unsafe_allow_html=True,
    )

    c1, c2 = st.columns(2)
    with c1:
        tone = st.selectbox(
            "Tone", ["Professional", "Friendly", "Formal"], label_visibility="visible"
        )
    with c2:
        email_type = st.selectbox(
            "Category", ["Inquiry", "Complaint", "Refund"], label_visibility="visible"
        )

    st.markdown("")  # spacer

    # Generate button
    generate_clicked = st.button(
        "✨  Generate Response",
        type="primary",
        use_container_width=True,
        key="generate_btn",
    )


# ── RIGHT COLUMN: Output ─────────────────────────────────────────────────────
with col_right:
    st.markdown('<div class="card-label">🤖 AI Response</div>', unsafe_allow_html=True)

    # Handle generation
    if generate_clicked:
        is_valid, msg = validate_email_input(email_input)
        if not is_valid:
            st.error(msg)
        elif not api_status["gemini_available"]:
            st.error("Gemini API not configured — add GEMINI_API_KEY to .env")
        else:
            with st.spinner("Generating…"):
                result = generate_email_response(
                    email_input, tone, email_type, "Gemini"
                )

            if result["success"]:
                st.session_state.generated_response = result
            else:
                st.error(result["error"])

    # Display response
    response = st.session_state.get("generated_response")

    if response and response.get("success"):
        reply = response["response"]

        st.markdown(f'<div class="response-card">{reply}</div>', unsafe_allow_html=True)

        # Action buttons
        st.markdown("")
        c1, c2 = st.columns(2)
        with c1:
            if st.button("📋  Copy", use_container_width=True, key="copy_btn"):
                if copy_to_clipboard(reply):
                    st.success("Copied to clipboard!")
                else:
                    st.info("Select text and press Cmd+C")
        with c2:
            st.download_button(
                "↓  Download .txt",
                data=reply,
                file_name="ai_response.txt",
                mime="text/plain",
                use_container_width=True,
            )

        # Stats
        stats = get_stats(email_input, reply)
        st.markdown(
            f"""
        <div class="stats-grid">
            <div class="stat-card"><div class="stat-num">{stats['original_words']}</div><div class="stat-lbl">Input Words</div></div>
            <div class="stat-card"><div class="stat-num">{stats['reply_words']}</div><div class="stat-lbl">Reply Words</div></div>
            <div class="stat-card"><div class="stat-num">{stats['original_chars']}</div><div class="stat-lbl">Input Chars</div></div>
            <div class="stat-card"><div class="stat-num">{stats['reply_chars']}</div><div class="stat-lbl">Reply Chars</div></div>
        </div>
        """,
            unsafe_allow_html=True,
        )

        # Model tag
        model_used = response.get("model", "Gemini")
        tokens = response.get("tokens_used", 0)
        token_str = f" · {tokens} tokens" if tokens else ""
        st.caption(f"Generated with **{model_used}**{token_str}")

    else:
        # Empty state
        st.markdown(
            """
        <div class="response-card" style="text-align:center; opacity:0.35; padding: 4rem 2rem;">
            <div style="font-size: 2.5rem; margin-bottom: 0.8rem;">✦</div>
            <div style="font-size: 0.95rem; color: #94a3b8;">Paste a customer email and click Generate</div>
        </div>
        """,
            unsafe_allow_html=True,
        )


# ─── Footer ──────────────────────────────────────────────────────────────────
st.markdown('<div class="sep"></div>', unsafe_allow_html=True)
st.markdown(
    """
<div class="footer-text">
    Built with <span>Streamlit</span> & <span>Google Gemini</span> · Secure · Fast · Intelligent
</div>
""",
    unsafe_allow_html=True,
)

import streamlit as st

# ─── PAGE CONFIG ─────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="TechBot ✦",
    page_icon="✦",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# ─── SESSION STATE ────────────────────────────────────────────────────────────
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "✦ <strong>Welcome! I'm TechBot</strong> — your always-on AI tech expert.<br><br>"
                       "Whether it's a stubborn Wi-Fi connection, a printer throwing a tantrum, a sluggish PC, "
                       "or a mystery error code — just describe the problem and I'll walk you through a fix, step by step.<br><br>"
                       "💬 <em>What's giving you trouble today?</em>",
        }
    ]

# ─── GLOBAL CSS ──────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@700;800&family=Plus+Jakarta+Sans:wght@300;400;500;600&display=swap');

*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

html, body,
[data-testid="stAppViewContainer"],
[data-testid="stMain"] {
    background: #07080f !important;
    font-family: 'Plus Jakarta Sans', sans-serif;
    color: #e2e0ff;
}

[data-testid="stMainBlockContainer"] {
    max-width: 780px;
    padding: 0 1.5rem 7rem 1.5rem;
}

/* Layered mesh background */
[data-testid="stAppViewContainer"]::before {
    content: '';
    position: fixed;
    inset: 0;
    background:
        radial-gradient(ellipse 70% 55% at 15% 15%, #4f0aad28 0%, transparent 65%),
        radial-gradient(ellipse 55% 45% at 85% 85%, #0a34ad28 0%, transparent 65%),
        radial-gradient(ellipse 45% 35% at 50% 50%, #06b6d415 0%, transparent 60%),
        radial-gradient(ellipse 30% 25% at 80% 10%, #ec489920 0%, transparent 55%);
    pointer-events: none;
    z-index: 0;
}

/* Subtle grid */
[data-testid="stAppViewContainer"]::after {
    content: '';
    position: fixed;
    inset: 0;
    background-image:
        linear-gradient(#ffffff04 1px, transparent 1px),
        linear-gradient(90deg, #ffffff04 1px, transparent 1px);
    background-size: 44px 44px;
    pointer-events: none;
    z-index: 0;
}

[data-testid="stMain"] { position: relative; z-index: 1; }

/* ── HEADER ── */
.tb-header { text-align: center; padding: 3.5rem 0 0.4rem; }

.tb-logo-wrap {
    display: inline-block;
    margin-bottom: 1.3rem;
    position: relative;
}
.tb-logo {
    width: 90px; height: 90px;
    border-radius: 28px;
    background: linear-gradient(135deg, #8b5cf6 0%, #3b82f6 50%, #06b6d4 100%);
    display: inline-flex;
    align-items: center;
    justify-content: center;
    font-size: 2.5rem;
    box-shadow: 0 0 0 1px #ffffff18, 0 0 40px #8b5cf666, 0 0 90px #3b82f633;
    animation: logo-breathe 4s ease-in-out infinite;
    position: relative;
    z-index: 1;
}
.tb-logo-halo {
    position: absolute;
    inset: -12px;
    border-radius: 38px;
    border: 1px solid #8b5cf622;
    animation: halo-spin 9s linear infinite;
}
.tb-logo-halo2 {
    position: absolute;
    inset: -22px;
    border-radius: 48px;
    border: 1px solid #3b82f618;
    animation: halo-spin 14s linear infinite reverse;
}
@keyframes logo-breathe {
    0%,100% { box-shadow: 0 0 0 1px #ffffff18, 0 0 40px #8b5cf666, 0 0 90px #3b82f633; transform: translateY(0); }
    50%      { box-shadow: 0 0 0 1px #ffffff28, 0 0 60px #a78bfa88, 0 0 130px #3b82f655; transform: translateY(-5px); }
}
@keyframes halo-spin { to { transform: rotate(360deg); } }

.tb-title {
    font-family: 'Syne', sans-serif;
    font-size: 3.2rem;
    font-weight: 800;
    letter-spacing: -2px;
    line-height: 1;
    margin-bottom: 0.5rem;
    background: linear-gradient(90deg, #c4b5fd 0%, #60a5fa 40%, #34d399 70%, #c4b5fd 100%);
    background-size: 200% auto;
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    animation: shimmer 5s linear infinite;
}
@keyframes shimmer { to { background-position: 200% center; } }

.tb-sub {
    font-size: 0.82rem;
    color: #5a5778;
    letter-spacing: 0.14em;
    text-transform: uppercase;
    font-weight: 600;
}

/* Status pill */
.status-row {
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 0.5rem;
    margin: 1rem 0 2rem;
}
.status-pill {
    display: inline-flex;
    align-items: center;
    gap: 0.45rem;
    background: #34d39915;
    border: 1px solid #34d39933;
    border-radius: 100px;
    padding: 0.3rem 0.9rem;
}
.status-dot {
    width: 7px; height: 7px;
    border-radius: 50%;
    background: #34d399;
    box-shadow: 0 0 8px #34d39999;
    animation: dot-pulse 2s ease-in-out infinite;
}
@keyframes dot-pulse {
    0%,100% { opacity: 1; transform: scale(1); }
    50%      { opacity: 0.4; transform: scale(0.65); }
}
.status-text {
    font-size: 0.72rem;
    color: #34d399;
    letter-spacing: 0.1em;
    font-weight: 700;
}

/* ── HERO ICONS ── */
.hero-wrap { text-align: center; margin: 0 0 1.5rem; }
.hero-icon-row {
    display: flex;
    justify-content: center;
    gap: 0.9rem;
    margin-bottom: 1.1rem;
}
.hero-icon {
    width: 60px; height: 60px;
    border-radius: 20px;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    font-size: 1.65rem;
    border: 1px solid #ffffff0e;
    transition: transform 0.25s cubic-bezier(.22,.68,0,1.4), box-shadow 0.25s;
    cursor: default;
}
.hero-icon:hover { transform: translateY(-7px) scale(1.1); }

.hi1 { background: linear-gradient(135deg, #3d0a6e55, #1a003888); box-shadow: 0 4px 20px #a855f718; }
.hi1:hover { box-shadow: 0 10px 36px #a855f766; }
.hi2 { background: linear-gradient(135deg, #0a1a6e55, #000d3888); box-shadow: 0 4px 20px #3b82f618; }
.hi2:hover { box-shadow: 0 10px 36px #3b82f666; }
.hi3 { background: linear-gradient(135deg, #0a3a3a55, #00282888); box-shadow: 0 4px 20px #06b6d418; }
.hi3:hover { box-shadow: 0 10px 36px #06b6d466; }
.hi4 { background: linear-gradient(135deg, #3a2a0055, #1a120088); box-shadow: 0 4px 20px #f59e0b18; }
.hi4:hover { box-shadow: 0 10px 36px #f59e0b66; }
.hi5 { background: linear-gradient(135deg, #3a0a1e55, #1a001088); box-shadow: 0 4px 20px #ec489918; }
.hi5:hover { box-shadow: 0 10px 36px #ec489966; }

/* ── BADGES ── */
.hero-badges {
    display: flex;
    flex-wrap: wrap;
    justify-content: center;
    gap: 0.5rem;
    margin-bottom: 1.6rem;
}
.hbadge {
    padding: 0.38rem 1rem;
    border-radius: 100px;
    font-size: 0.73rem;
    font-weight: 600;
    letter-spacing: 0.04em;
    transition: transform 0.2s, box-shadow 0.2s;
    cursor: default;
}
.hbadge:hover { transform: translateY(-2px); }
.hb1 { background: #3d0a6e22; border: 1px solid #a855f766; color: #c084fc; }
.hb2 { background: #0a1a6e22; border: 1px solid #60a5fa66; color: #93c5fd; }
.hb3 { background: #0a3a3a22; border: 1px solid #2dd4bf66; color: #5eead4; }
.hb4 { background: #2a1a0022; border: 1px solid #fbbf2466; color: #fcd34d; }

.glow-sep {
    height: 1px;
    background: linear-gradient(90deg, transparent, #8b5cf644, #06b6d444, transparent);
    margin: 0 0 2rem;
}

/* ── CHAT ── */
.chat-wrap { display: flex; flex-direction: column; gap: 1.1rem; }
.msg-row {
    display: flex;
    animation: msg-in 0.4s cubic-bezier(.22,.68,0,1.2) both;
}
.msg-row.user { justify-content: flex-end; }
.msg-row.bot  { justify-content: flex-start; }
@keyframes msg-in {
    from { opacity: 0; transform: translateY(14px) scale(0.96); }
    to   { opacity: 1; transform: translateY(0) scale(1); }
}

.msg-row.user .bubble,
.msg-row.user .bubble *,
div.user-bubble,
div.user-bubble * {
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
}
.msg-row.bot .bubble,
.msg-row.bot .bubble *,
div.bot-bubble,
div.bot-bubble * {
    color: #ddd6fe !important;
    -webkit-text-fill-color: #ddd6fe !important;
}

.bot-av {
    width: 38px; height: 38px;
    border-radius: 14px;
    background: linear-gradient(135deg, #8b5cf6, #3b82f6);
    display: flex; align-items: center; justify-content: center;
    font-size: 1.1rem;
    flex-shrink: 0;
    margin-right: 0.7rem;
    margin-top: 2px;
    box-shadow: 0 0 20px #8b5cf655;
}

.bubble {
    max-width: 76%;
    padding: 0.9rem 1.2rem;
    border-radius: 20px;
    font-size: 0.92rem;
    line-height: 1.65;
}

.user-bubble {
    background: linear-gradient(135deg, #7c3aed, #2563eb);
    color: #ffffff !important;
    border-bottom-right-radius: 5px;
    box-shadow: 0 4px 28px #7c3aed44, inset 0 1px 0 #ffffff22;
}
.user-bubble * {
    color: #ffffff !important;
}

.bot-bubble {
    background: linear-gradient(135deg, #ffffff0b, #ffffff07);
    color: #ddd6fe;
    border: 1px solid #ffffff14;
    border-bottom-left-radius: 5px;
    backdrop-filter: blur(16px);
    box-shadow: 0 4px 28px #00000055, inset 0 1px 0 #ffffff08;
}

/* ── STREAMLIT OVERRIDES ── */
[data-testid="stChatInput"],
[data-testid="stChatInput"] > div,
[data-testid="stChatInput"] > div > div,
[data-testid="stChatInput"] > div > div > div {
    background: #0d0d25 !important;
    border: 1px solid #8b5cf644 !important;
    border-radius: 18px !important;
    backdrop-filter: blur(20px) !important;
    box-shadow: 0 0 40px #8b5cf622 !important;
}
[data-testid="stChatInput"] textarea,
[data-testid="stChatInput"] textarea:focus {
    background: #0d0d25 !important;
    background-color: #0d0d25 !important;
    color: #e2e0ff !important;
    -webkit-text-fill-color: #e2e0ff !important;
    font-family: 'Plus Jakarta Sans', sans-serif !important;
    font-size: 0.94rem !important;
    caret-color: #a78bfa !important;
    border: none !important;
    box-shadow: none !important;
}
[data-testid="stChatInput"] textarea::placeholder {
    color: #4a4870 !important;
    -webkit-text-fill-color: #4a4870 !important;
}
[data-testid="stChatInput"] button {
    background: linear-gradient(135deg, #7c3aed, #2563eb) !important;
    border-radius: 12px !important;
    box-shadow: 0 0 16px #7c3aed55 !important;
}

.stButton > button {
    background: #ffffff07 !important;
    border: 1px solid #ffffff14 !important;
    border-radius: 12px !important;
    color: #9d8fd4 !important;
    font-family: 'Plus Jakarta Sans', sans-serif !important;
    font-size: 0.82rem !important;
    font-weight: 600 !important;
    letter-spacing: 0.03em !important;
    padding: 0.4rem 1.2rem !important;
    transition: all 0.2s !important;
    width: 100%;
}
.stButton > button:hover {
    background: #8b5cf618 !important;
    border-color: #8b5cf655 !important;
    color: #c4b5fd !important;
    transform: translateY(-1px) !important;
    box-shadow: 0 4px 20px #8b5cf622 !important;
}

[data-testid="stSpinner"] p { color: #a78bfa !important; }
/* Hide Streamlit chrome */
#MainMenu, footer, header { visibility: hidden; }
[data-testid="stDecoration"] { display: none; }

/* Force bubble text colors regardless of Streamlit wrappers */
[data-testid="stMarkdown"] .user-bubble,
[data-testid="stMarkdown"] .user-bubble *,
[data-testid="stMarkdownContainer"] .user-bubble,
[data-testid="stMarkdownContainer"] .user-bubble * {
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
}
[data-testid="stMarkdown"] .bot-bubble,
[data-testid="stMarkdown"] .bot-bubble *,
[data-testid="stMarkdownContainer"] .bot-bubble,
[data-testid="stMarkdownContainer"] .bot-bubble * {
    color: #ddd6fe !important;
    -webkit-text-fill-color: #ddd6fe !important;
}
[data-testid="stBottomBlockContainer"] {
    background: linear-gradient(to top, #07080f 70%, transparent) !important;
    padding-top: 1.5rem !important;
}
</style>
""", unsafe_allow_html=True)


# ─── HEADER ──────────────────────────────────────────────────────────────────
st.markdown("""
<div class="tb-header">
    <div class="tb-logo-wrap">
        <div class="tb-logo-halo"></div>
        <div class="tb-logo-halo2"></div>
        <div class="tb-logo">✦</div>
    </div>
    <div class="tb-title">TechBot ✦</div>
    <div class="tb-sub">AI-powered tech support &nbsp;&middot;&nbsp; always online</div>
</div>
<div class="status-row">
    <div class="status-pill">
        <div class="status-dot"></div>
        <span class="status-text">ONLINE &nbsp;&middot;&nbsp; READY TO HELP</span>
    </div>
</div>
""", unsafe_allow_html=True)

# ─── CLEAR BUTTON ────────────────────────────────────────────────────────────
col1, col2, col3 = st.columns([1.5, 1, 1.5])

# ─── HERO ICONS + BADGES ─────────────────────────────────────────────────────
# st.markdown("""
# <div class="hero-wrap">
#     <div class="hero-icon-row">
#         <div class="hero-icon hi1">🔌</div>
#         <div class="hero-icon hi2">🖨️</div>
#         <div class="hero-icon hi3">💻</div>
#         <div class="hero-icon hi4">🔧</div>
#         <div class="hero-icon hi5">🛡️</div>
#     </div>
#     <div class="hero-badges">
#         <span class="hbadge hb1">⚡ Wi-Fi &amp; Network</span>
#         <span class="hbadge hb2">🖨️ Printers</span>
#         <span class="hbadge hb3">💻 PC &amp; Laptops</span>
#         <span class="hbadge hb4">🔧 Hardware</span>
#     </div>
# </div>
# <div class="glow-sep"></div>
# """, unsafe_allow_html=True)

# ─── CHAT MESSAGES ───────────────────────────────────────────────────────────
st.markdown('<div class="chat-wrap">', unsafe_allow_html=True)
for msg in st.session_state.messages:
    if msg["role"] == "user":
        st.markdown(f"""
        <div class="msg-row user">
            <div class="bubble user-bubble">{msg["content"]}</div>
        </div>""", unsafe_allow_html=True)
    else:
        st.markdown(f"""
        <div class="msg-row bot">
            <div class="bot-av">✦</div>
            <div class="bubble bot-bubble">{msg["content"]}</div>
        </div>""", unsafe_allow_html=True)
st.markdown('</div>', unsafe_allow_html=True)

# ─── CHAT INPUT ──────────────────────────────────────────────────────────────
query = st.chat_input("Ask me anything about your tech issue…")
if query:
    st.session_state.messages.append({"role": "user", "content": query})
    with st.spinner("✦ Thinking…"):
        try:
            from rag import answer_question
            answer, _ = answer_question(query)
        except Exception as e:
            answer = (
                f"⚠️ Couldn't reach the RAG backend: <code>{e}</code><br>"
                "Make sure <strong>rag.py</strong> is in the same folder and working correctly."
            )
    st.session_state.messages.append({"role": "assistant", "content": answer})
    st.rerun()
import streamlit as st
from rag import answer_question

# ---------------- Page Config ----------------
st.set_page_config(
    page_title="Tech Buddy 🤖",
    page_icon="🤖",
    layout="centered"
)

# ---------------- Custom CSS ----------------
st.markdown("""
<style>
body {
    background: linear-gradient(135deg, #e0f2fe, #fdf2f8);
}

/* Header */
.header {
    text-align: center;
    margin-bottom: 30px;
}
.header h1 {
    font-size: 42px;
    font-weight: 700;
}
.header p {
    color: #6b7280;
    font-size: 16px;
}

/* Chat container */
.chat {
    display: flex;
    flex-direction: column;
    gap: 14px;
}

/* User bubble */
.user {
    align-self: flex-end;
    background: linear-gradient(135deg, #60a5fa, #3b82f6);
    color: white;
    padding: 14px 18px;
    border-radius: 18px 18px 4px 18px;
    max-width: 75%;
    animation: fadeIn 0.3s ease-in-out;
}

/* Bot bubble */
.bot {
    align-self: flex-start;
    background: white;
    color: #111827;
    padding: 14px 18px;
    border-radius: 18px 18px 18px 4px;
    max-width: 75%;
    border-left: 4px solid #8b5cf6;
    box-shadow: 0px 4px 12px rgba(0,0,0,0.05);
    animation: fadeIn 0.3s ease-in-out;
}

/* Avatar */
.avatar {
    font-size: 18px;
    margin-right: 6px;
}

/* Animation */
@keyframes fadeIn {
    from { opacity: 0; transform: translateY(5px); }
    to { opacity: 1; transform: translateY(0); }
}

/* Input box */
.stChatInput textarea {
    border-radius: 14px !important;
    border: 2px solid #c7d2fe !important;
}
</style>
""", unsafe_allow_html=True)

# ---------------- Header ----------------
st.markdown("""
<div class="header">
    <h1>🤖 Tech Buddy</h1>
    <p>Your friendly tech helper</p>
</div>
""", unsafe_allow_html=True)

# ---------------- Session State ----------------
if "messages" not in st.session_state:
    st.session_state.messages = []

# ---------------- Chat Messages ----------------
st.markdown("<div class='chat'>", unsafe_allow_html=True)

for msg in st.session_state.messages:
    if msg["role"] == "user":
        st.markdown(
            f"<div class='user'><span class='avatar'>🙋</span>{msg['content']}</div>",
            unsafe_allow_html=True
        )
    else:
        st.markdown(
            f"<div class='bot'><span class='avatar'>🤖</span>{msg['content']}</div>",
            unsafe_allow_html=True
        )

st.markdown("</div>", unsafe_allow_html=True)

# ---------------- Input ----------------
query = st.chat_input("Ask me a tech question...")

if query:
    st.session_state.messages.append({"role": "user", "content": query})

    with st.spinner("🤖 Thinking..."):
        answer, _ = answer_question(query)

    st.session_state.messages.append({"role": "assistant", "content": answer})
    st.rerun()
import os
import streamlit as st
import pickle

from rag_engine import generate_answer
from memory import ConversationMemory

# -------------------------
# Page config
# -------------------------
st.set_page_config(
    page_title="Resume Intelligence Assistant",
    page_icon="📄",
    layout="centered"
)

st.title("📄 Resume Intelligence Assistant")
st.caption("Ask questions about my resume using an AI assistant")

# -------------------------
# Environment check
# -------------------------
if not os.getenv("HF_API_TOKEN"):
    st.error(
        "HF_API_TOKEN is not set. "
        "Please configure it in Streamlit Cloud → Secrets."
    )
    st.stop()

# -------------------------
# Constants
# -------------------------
INDEX_PATH = os.path.join("data", "index.pkl")

# -------------------------
# Session state init
# -------------------------
if "memory" not in st.session_state:
    st.session_state.memory = ConversationMemory(max_turns=3)

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "index" not in st.session_state:
    st.session_state.index = None

# -------------------------
# Load pre-built index
# -------------------------
if st.session_state.index is None:
    if not os.path.exists(INDEX_PATH):
        st.error(
            "Resume index not found. "
            "Please run build_index.py before deploying."
        )
        st.stop()

    with st.spinner("Loading resume knowledge base..."):
        with open(INDEX_PATH, "rb") as f:
            st.session_state.index = pickle.load(f)

    st.success("Resume loaded successfully!")

# -------------------------
# Chat UI
# -------------------------
for role, message in st.session_state.chat_history:
    with st.chat_message(role):
        st.markdown(message)

user_input = st.chat_input("Ask a question about the resume")

if user_input:
    # User message
    st.session_state.chat_history.append(("user", user_input))
    with st.chat_message("user"):
        st.markdown(user_input)

    # Retrieve relevant chunks
    retrieved_chunks = st.session_state.index.search(
        user_input,
        top_k=2
    )

    # Generate answer
    with st.spinner("Thinking..."):
        answer = generate_answer(
            user_input,
            retrieved_chunks,
            st.session_state.memory
        )

    # Assistant message
    st.session_state.chat_history.append(("assistant", answer))
    with st.chat_message("assistant"):
        st.markdown(answer)

# -------------------------
# Controls
# -------------------------
if st.button("🧹 Clear conversation"):
    st.session_state.chat_history = []
    st.session_state.memory = ConversationMemory(max_turns=3)
    st.experimental_rerun()

# -------------------------
# Footer
# -------------------------
st.markdown("---")
st.caption(
    "⚠️ Demo app. Answers are generated strictly from resume content."
)

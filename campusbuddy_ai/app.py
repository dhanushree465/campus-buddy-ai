import os
import streamlit as st
from openai import OpenAI

st.set_page_config(
    page_title="CampusBuddy AI",
    page_icon="🎓",
    layout="centered",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
:root { --primary: #3157d5; }
.stApp { background: #f5f7ff; }
.block-container { max-width: 900px; padding-top: 2rem; }
.hero {
    padding: 1.5rem; border-radius: 20px;
    background: linear-gradient(120deg, #172554, #3157d5);
    color: white; margin-bottom: 1.2rem;
}
.hero h1 { color: white; margin: 0; font-size: 2.1rem; }
.hero p { color: #e0e7ff; margin: .45rem 0 0 0; }
div[data-testid="stChatMessage"] { border-radius: 14px; }
.small-note { color: #64748b; font-size: .85rem; }
</style>
""", unsafe_allow_html=True)

def get_api_key():
    try:
        key = st.secrets.get("OPENAI_API_KEY", "")
    except Exception:
        key = ""
    return key or os.getenv("OPENAI_API_KEY", "")

SYSTEM_PROMPT = """
You are CampusBuddy AI, a helpful and careful college assistant.
Help students understand academic subjects, programming (C, Java, Python),
exam preparation, assignments, project planning, resumes, careers and internships.
Use clear, student-friendly explanations with examples and numbered steps when useful.
For programming questions, explain the logic and provide runnable code when appropriate.
Do not claim to know private or official college information unless the user provides it.
If a question needs current or official information you do not have, say so clearly.
Be encouraging, accurate, and concise unless the student asks for detail.
"""

with st.sidebar:
    st.title("🎓 CampusBuddy AI")
    st.caption("Your smart college companion")
    st.divider()
    st.markdown("**What I can help with**")
    st.markdown("- 📚 Academic concepts\n- 💻 C, Java & Python\n- 📝 Exam preparation\n- 🧩 Assignments & projects\n- 🚀 Career & internships")
    st.divider()
    if st.button("🗑️ Clear conversation", use_container_width=True):
        st.session_state.messages = []
        st.rerun()
    st.caption("Tip: Share your subject, semester and question for a more useful answer.")

st.markdown("""
<div class="hero">
  <h1>🎓 CampusBuddy AI</h1>
  <p>Your Smart College Assistant · Learn, build and prepare with confidence.</p>
</div>
""", unsafe_allow_html=True)

if "messages" not in st.session_state:
    st.session_state.messages = []

api_key = get_api_key()
if not api_key:
    st.warning("The app is ready, but the OpenAI API key has not been configured.")
    st.markdown("""
    **To connect the AI:**
    1. In your hosting platform, open the app's **Secrets** settings.
    2. Add a secret named `OPENAI_API_KEY`.
    3. Paste your API key as its value and save.
    4. Restart or rerun the app.

    Keep the key private. Never paste it into `app.py` or commit it to GitHub.
    """)
    st.stop()

client = OpenAI(api_key=api_key)

if not st.session_state.messages:
    st.subheader("Hello! What are you working on today?")
    suggestions = [
        "Explain OOP concepts in Java with examples",
        "Teach me Python loops from basics",
        "Help me prepare a 7-day exam study plan",
        "Suggest a mini project for CSE students",
    ]
    cols = st.columns(2)
    for i, suggestion in enumerate(suggestions):
        if cols[i % 2].button(suggestion, use_container_width=True, key=f"suggest_{i}"):
            st.session_state.pending_prompt = suggestion
            st.rerun()

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

prompt = st.chat_input("Ask CampusBuddy anything...")
if not prompt and st.session_state.get("pending_prompt"):
    prompt = st.session_state.pop("pending_prompt")

if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("CampusBuddy is thinking..."):
            try:
                response = client.responses.create(
                    model="gpt-4.1-mini",
                    instructions=SYSTEM_PROMPT,
                    input=[
                        {"role": m["role"], "content": m["content"]}
                        for m in st.session_state.messages
                    ],
                )
                answer = response.output_text or "I couldn't generate a response. Please try again."
                st.markdown(answer)
                st.session_state.messages.append({"role": "assistant", "content": answer})
            except Exception as exc:
                st.error("I couldn't reach the AI service. Check your API key, API billing and internet connection.")
                st.caption(f"Technical detail: {exc}")

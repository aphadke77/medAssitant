"""
Streamlit chat UI for MedGemma running locally via Ollama.

Setup:
    pip install streamlit ollama pypdf --break-system-packages
    ollama pull medgemma:4b
    ollama serve   # if not already running

Run:
    streamlit run medgemma_chat.py
"""

import io
import streamlit as st
import ollama
from pypdf import PdfReader


def extract_text(file) -> str:
    """Extract text from an uploaded PDF or TXT file."""
    if file.type == "application/pdf":
        reader = PdfReader(io.BytesIO(file.getvalue()))
        return "\n".join(page.extract_text() or "" for page in reader.pages)
    return file.getvalue().decode("utf-8", errors="ignore")

st.set_page_config(page_title="MedGemma Assistant", page_icon="🩺")
st.title("🩺 MedGemma Local Assistant")
st.caption(
    "Running locally via Ollama. Developer model, not a medical device — "
    "not for real diagnosis or treatment decisions."
)

# --- Sidebar controls ---
with st.sidebar:
    st.header("Settings")
    model = st.selectbox("Model", ["medgemma:4b", "medgemma:27b"], index=0)
    system_prompt = st.text_area(
        "System prompt",
        value="You are a medical education assistant. Explain your reasoning clearly.",
        height=100,
    )
    uploaded_image = st.file_uploader("Attach image (X-ray, skin lesion, etc.)", type=["png", "jpg", "jpeg"])
    uploaded_report = st.file_uploader("Attach lab report (PDF or TXT)", type=["pdf", "txt"])
    if st.button("Clear conversation"):
        st.session_state.messages = []

# --- Chat state ---
if "messages" not in st.session_state:
    st.session_state.messages = []

# --- Render history ---
for msg in st.session_state.messages:
    with st.expander(f"**{msg['role'].title()}**", expanded=True):
        st.markdown(msg.get("display", msg["content"]))
        if msg.get("image"):
            st.image(msg["image"])

# --- Handle new input ---
with st.form("chat_form"):
    prompt = st.text_input("Ask MedGemma something...")
    submitted = st.form_submit_button("Send")

if submitted and prompt:
    # If a lab report was attached, extract its text and prepend it as context
    display_prompt = prompt
    send_prompt = prompt
    if uploaded_report is not None:
        report_text = extract_text(uploaded_report)
        send_prompt = (
            f"Here is a lab report:\n\n{report_text}\n\n"
            f"Question: {prompt}"
        )
        display_prompt = f"📄 *(Attached: {uploaded_report.name})*\n\n{prompt}"

    user_msg = {"role": "user", "content": send_prompt, "display": display_prompt}
    image_bytes = None
    if uploaded_image is not None:
        image_bytes = uploaded_image.getvalue()
        user_msg["image"] = image_bytes

    st.session_state.messages.append(user_msg)
    with st.expander("**You**", expanded=True):
        st.markdown(display_prompt)
        if image_bytes:
            st.image(image_bytes)

    # Build message list for Ollama, including system prompt
    ollama_messages = [{"role": "system", "content": system_prompt}]
    for m in st.session_state.messages:
        entry = {"role": m["role"], "content": m["content"]}
        if m.get("image"):
            entry["images"] = [m["image"]]
        ollama_messages.append(entry)

    with st.expander("**Assistant**", expanded=True):
        placeholder = st.empty()
        full_response = ""
        try:
            stream = ollama.chat(model=model, messages=ollama_messages, stream=True)
            for chunk in stream:
                full_response += chunk["message"]["content"]
                placeholder.markdown(full_response + "▌")
            placeholder.markdown(full_response)
        except Exception as e:
            full_response = f"Error contacting Ollama: {e}"
            placeholder.error(full_response)

    st.session_state.messages.append({"role": "assistant", "content": full_response})

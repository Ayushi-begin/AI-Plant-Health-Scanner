# ==========================================================
# FILE: frontend/pages/chatbot.py
# ==========================================================

import streamlit as st
import requests


# ==========================================================
# 🔗 Backend Chatbot Endpoint
# ==========================================================
BASE_URL = "http://localhost:5000/chatbot"

# ==========================================================
# 🌿 Page Config
# ==========================================================
st.set_page_config(page_title="AI Plant Chatbot", page_icon="🤖", layout="wide")

st.markdown(
    """
    <h2 style='color:#2E7D32; text-align:center;'>🤖 AI Plant Health Chatbot</h2>
    <p style='text-align:center;'>Ask anything about plant diseases, treatments, fertilizers, or care tips!</p>
    """,
    unsafe_allow_html=True
)

# ==========================================================
# 🧠 Initialize Chat History
# ==========================================================
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# ==========================================================
# 💬 Function to Get Bot Response
# ==========================================================
def get_bot_response(user_message):
    """
    OBJECTIVE:
        Send user's message to backend chatbot endpoint.

    INPUT:
        user_message : str

    OUTPUT:
        bot_response : str
    """
    try:
        payload = {"message": user_message}
        response = requests.post(BASE_URL, json=payload)

        if response.status_code == 200:
            data = response.json()
            return data.get("data", {}).get("reply", "Sorry, I didn't get that.")
        else:
            return f"⚠️ Error: {response.text}"
    except Exception as e:
        return f"❌ Failed to connect to chatbot API: {e}"

# ==========================================================
# ✅ Callback to Handle Send
# ==========================================================
def handle_send():
    user_input = st.session_state.user_input.strip()
    if not user_input:
        st.warning("Please enter a message.")
        return

    # Add user message
    st.session_state.chat_history.append({"role": "user", "content": user_input})

    # Get bot response
    bot_reply = get_bot_response(user_input)

    # Add bot message
    st.session_state.chat_history.append({"role": "bot", "content": bot_reply})

    # ✅ Clear input safely inside callback
    st.session_state.user_input = ""

# ==========================================================
# 🧾 Chat UI Section
# ==========================================================
st.markdown("---")
st.subheader("🌻Chat with Plant Expert (GREENY)")

# Chat history display
for chat in st.session_state.chat_history:
    if chat["role"] == "user":
        st.markdown(f"🐨 **ME:** {chat['content']}")
    else:
        st.markdown(f"🌻**GREENY:** {chat['content']}")

# ==========================================================
# 🧑 User Input
# ==========================================================
st.text_input("Type your message here...", key="user_input", on_change=handle_send)

# ==========================================================
# 🧹 Clear Chat Button
# ==========================================================
if st.button("🗑️ Clear Chat", use_container_width=True):
    st.session_state.chat_history = []
    st.rerun()

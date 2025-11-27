import streamlit as st
import google.generativeai as ai
from dotenv import load_dotenv
import os

# ------------------ CONFIG ------------------ #
# Load API Key securely from .env
load_dotenv()
API_KEY = os.getenv("GOOGLE_API_KEY")
ai.configure(api_key=API_KEY)

# Streamlit page setup
st.set_page_config(page_title="🩺 Healthcare Assistant Chatbot", layout="wide")

# ------------------ SIDEBAR ------------------ #
with st.sidebar:
    st.title("🩺 Healthcare Assistant")
    st.markdown("""
    This chatbot helps with:
    - ✅ General health tips  
    - 🍎 Nutrition & fitness  
    - 🧘 Mental wellness  
    - ⚕️ Preventive care  
    
    **Disclaimer:** Not a substitute for professional medical advice.  
    Always consult a doctor for diagnosis & treatment.
    """)
    if st.button("Clear Chat"):
        st.session_state.messages = []

# ------------------ AI SYSTEM INSTRUCTIONS ------------------ #
instruction = (
    "You are a professional healthcare assistant chatbot. "
    "Provide advice in a structured format with the following sections: "
    "✅ **Advice** (general guidance), "
    "📝 **Recommendations** (lifestyle tips, safe over-the-counter remedies), "
    "⚠️ **Warning** (when to see a doctor). "
    "Always be empathetic, clear, and safe. "
    "Do NOT prescribe restricted medicines."
)

# Initialize Model
model = ai.GenerativeModel(
    model_name="gemini-1.5-flash",
    system_instruction=instruction
)
chat = model.start_chat()

# ------------------ CONVERSATION MEMORY ------------------ #
if "messages" not in st.session_state:
    st.session_state.messages = []

# ------------------ USER INPUT ------------------ #
user_message = st.chat_input("Type your message...")

if user_message:
    # Save user input
    st.session_state.messages.append({"role": "user", "text": user_message})

    # AI response
    response = chat.send_message(user_message)

    # Save AI reply
    st.session_state.messages.append({"role": "ai", "text": response.text})

# ------------------ DISPLAY CHAT ------------------ #
for msg in st.session_state.messages:
    if msg["role"] == "user":
        st.chat_message("user").markdown(msg["text"])
    else:
        # Structured markdown formatting
        st.chat_message("assistant").markdown(msg["text"])

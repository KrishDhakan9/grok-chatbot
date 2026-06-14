import os
import streamlit as st
from dotenv import load_dotenv
from chatbot import ChatBot

# Load .env file
load_dotenv()

API_KEY = os.getenv("GROQ_API_KEY")

st.set_page_config(
    page_title="Groq Chatbot",
    page_icon="🤖",
    layout="centered"
)

if not API_KEY:
    st.error("GROQ_API_KEY not found in .env file")
    st.stop()

# Create chatbot instance once
if "bot" not in st.session_state:
    st.session_state.bot = ChatBot(API_KEY)

if "messages" not in st.session_state:
    st.session_state.messages = []

st.title("🤖 Groq AI Chatbot")

# Display old messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Chat input
prompt = st.chat_input("Type your message...")

if prompt:
    # Show user message
    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    # Get bot response
    response = st.session_state.bot.get_response(prompt)

    st.session_state.messages.append(
        {"role": "assistant", "content": response}
    )

    with st.chat_message("assistant"):
        st.markdown(response)
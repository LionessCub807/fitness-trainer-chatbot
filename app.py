# app.py
import streamlit as st
from chatbot_core import build_chatbot

st.set_page_config(page_title="Personal Trainer", page_icon="💪")

# ---- Sidebar: Workout Tracker ----
with st.sidebar:
    st.header("Workout Tracker")
    if "workouts" not in st.session_state:
        st.session_state.workouts = [
            "Workout 1 - Monday",
            "Workout 2 - Tuesday",
            "Workout 3 - Wednesday",
        ]
    for w in st.session_state.workouts:
        st.write(w)

# ---- Main: Chat ----
st.title("Personal Trainer")

# Set up chatbot + chat history once per session
if "chatbot" not in st.session_state:
    st.session_state.chatbot = build_chatbot()
    st.session_state.session_id = "user-1"
    st.session_state.messages = [
        {"role": "assistant", "content": "Hey! I'm Fit, your personal trainer! What workout would you like to do?"}
    ]

# Render past messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# Chat input pinned at the bottom
user_input = st.chat_input("Chat with Fit")

if user_input:
    # Show user message immediately
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.write(user_input)

    # Get bot response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = st.session_state.chatbot.invoke(
                {"input": user_input},
                config={"configurable": {"session_id": st.session_state.session_id}},
            )
            st.write(response.content)
        
    st.session_state.messages.append({"role": "assistant", "content": response.content})
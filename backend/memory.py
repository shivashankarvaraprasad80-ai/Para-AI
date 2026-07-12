import streamlit as st
from backend.database import load_messages
from backend.prompts import system_prompt


def initialize_memory():

    if "chat_id" not in st.session_state:
        return

    saved_messages = load_messages(st.session_state.chat_id)

    st.session_state.messages = [
        {
            "role": "system",
            "content": system_prompt
        }
    ]

    for role, message in saved_messages:
        st.session_state.messages.append(
            {
                "role": role,
                "content": message
            }
        )


def clear_memory():

    st.session_state.messages = [
        {
            "role": "system",
            "content": system_prompt
        }
    ]
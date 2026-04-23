import streamlit as st
from app.orchestrator.engine import run_engine
from app.schemas.input_schema import UserInput

st.set_page_config(page_title="Customer Ops Chat", layout="centered")

st.title("🤖 Multi-Agent Customer Ops")

# session state for chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# display chat history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# input box
user_input = st.chat_input("Type your message...")

if user_input:
    # show user message
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.write(user_input)

    # call your multi-agent system
    res = run_engine(UserInput(user_id="demo-user", message=user_input))

    # show bot response
    st.session_state.messages.append({"role": "assistant", "content": res.response})
    with st.chat_message("assistant"):
        st.write(res.response)
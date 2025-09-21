import streamlit as st
from backend import chatbot  # Import your backend chatbot
from langchain_core.messages import HumanMessage

st.set_page_config(page_title="Chatbot Agent using Langgraph", layout="centered")

st.title("Chatbot Agent using Langgraph")
st.write("Ask anything and get a response from the chatbot!")

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Chat input at the very bottom, after conversation
user_input = st.chat_input("Type your message...")

if user_input:
    # Prepare messages for backend
    messages = [HumanMessage(content=msg) for speaker, msg in st.session_state.chat_history if speaker == "You"]
    messages.append(HumanMessage(content=user_input))
    initial_state = {"messages": messages}
    config = {"configurable": {"thread_id": "thread1"}}
    result = chatbot.invoke(initial_state, config=config)
    response = result['messages'][-1].content
    st.session_state.chat_history.append(("You", user_input))
    st.session_state.chat_history.append(("Bot", response))
    st.rerun()  # Correct method for rerunning the app

# Display chat messages from newest (top) to oldest (bottom)
for speaker, message in reversed(st.session_state.chat_history):
    if speaker == "You":
        st.markdown(
            f"<div style='background-color:#DCF8C6;padding:10px;border-radius:8px;margin-bottom:5px;color:black'><b>You:</b> {message}</div>",
            unsafe_allow_html=True
        )
    else:
        st.markdown(
            f"<div style='background-color:#F1F0F0;padding:10px;border-radius:8px;margin-bottom:5px;color:black'><b>Bot:</b> {message}</div>",
            unsafe_allow_html=True
        )
        # ..
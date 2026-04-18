import streamlit as st
from langgraph_backend import chatbot
from langchain_core.messages import HumanMessage

st.markdown(
    "<h2 style='text-align: center;'>🤖 AI Assistant | LangGraph Powered ⚡</h2>",
    unsafe_allow_html=True
)

thread_id = "user_1"
CONFIG = {"configurable": {"thread_id": thread_id}}

if "message_history" not in st.session_state:
    st.session_state["message_history"] = []

# show history
for message in st.session_state["message_history"]:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

user_input = st.chat_input("Type here...")

if user_input:
    # show user
    st.session_state["message_history"].append(
        {"role": "user", "content": user_input}
    )
    with st.chat_message("user"):
        st.markdown(user_input)

    # STREAMING
    with st.chat_message("assistant"):
        placeholder = st.empty()
        full_response = ""

        for msg, metadata in chatbot.stream(
            {"messages": [HumanMessage(content=user_input)]},
            config=CONFIG,
            stream_mode="messages"   
        ):
            # only take assistant tokens
            if msg.content:
                full_response += msg.content
                placeholder.markdown(full_response + "▌")

        placeholder.markdown(full_response)

    # save response
    st.session_state["message_history"].append(
        {"role": "assistant", "content": full_response}
    )
    
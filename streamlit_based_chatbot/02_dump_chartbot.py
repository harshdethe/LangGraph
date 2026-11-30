import streamlit as st

user_input=st.chat_input("typr here.....")

if 'message_history' not in st.session_state:
    st.session_state['message_history'] = []

for message in st.session_state['message_history']:
    with st.chat_message(message['role']):
        st.text(message['content'])

if user_input:
    st.session_state["message_history"].append({'role': 'user', 'content': user_input})
    with st.chat_message('user'):
        st.text(user_input)
    st.session_state["message_history"].append({'role': 'ai', 'content': user_input})
    with st.chat_message('ai'):
        st.text(user_input)


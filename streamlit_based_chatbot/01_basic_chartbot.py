import streamlit as st

with st.chat_message("ai"):
    st.text("hello hd ")
with st.chat_message("USER"):
    st.text("hello")

user_input=st.chat_input("typr here.....")

if user_input:
    with st.chat_message("user"):
        st.text(user_input)
import streamlit as st


def app(go_to):
    st.title("Log in")
    st.markdown("---")
    st.text_input("Login")
    st.text_input("Password", type="password")

    if st.button("Log in"):
        go_to("main")

import streamlit as st
import main
import files
import upload
import login
import home
import register


if "page" not in st.session_state:
    st.session_state.page = "home"
    st.rerun()


def go_to(page_name):
    st.session_state.page = page_name


if st.session_state.page == "main":
    main.app(go_to)
elif st.session_state.page == "upload":
    upload.app(go_to)
elif st.session_state.page == "login":
    login.app(go_to)
elif st.session_state.page == "files":
    files.app(go_to)
elif st.session_state.page == "home":
    home.app(go_to)
elif st.session_state.page == "register":
    register.app(go_to)

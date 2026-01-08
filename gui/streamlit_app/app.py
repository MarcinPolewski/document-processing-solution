import streamlit as st
import main
import files
import upload
import log_in


if "page" not in st.session_state:
    st.session_state.page = "log_in"


def go_to(page_name):
    st.session_state.page = page_name


if st.session_state.page == "main":
    main.app(go_to)
elif st.session_state.page == "upload":
    upload.app(go_to)
elif st.session_state.page == "log_in":
    log_in.app(go_to)
elif st.session_state.page == "files":
    files.app(go_to)

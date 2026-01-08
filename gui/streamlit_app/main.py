import streamlit as st


def app(go_to):

    upload_file_button, files_button, log_out_button = st.columns(3)
    query = st.text_input("Search a phrase", key="Search...")
    if query:
        st.write(f"Search for: {query}")

    if upload_file_button.button("upload file"):
        go_to("upload")
    if files_button.button("Your files"):
        go_to("files")
    if log_out_button.button("Log out"):
        go_to("log_in")

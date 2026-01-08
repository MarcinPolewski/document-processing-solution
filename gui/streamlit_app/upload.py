import streamlit as st


def app(go_to):
    st.title("Upload your files")

    st.file_uploader("Upload file")

    st.markdown("---")
    if st.button("close"):
        go_to("main")

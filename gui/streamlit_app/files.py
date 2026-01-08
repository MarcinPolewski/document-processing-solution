import streamlit as st


def app(go_to):

    st.write("files")
    st.markdown("---")
    if st.button("close"):
        go_to("main")

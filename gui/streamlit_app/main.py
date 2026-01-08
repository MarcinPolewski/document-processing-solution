import streamlit as st
import requests


def app(go_to):
    st.markdown(
        """
        <style>

        div.stButton > button {
            background-color: transparent !important;
            border: none !important;
            border-radius: 8px;
            padding: 8px 16px;
            font-size: 25px;
            cursor: pointer;
            box-shadow: none !important;
            transition: all 0.2s ease-in-out;
            width: 100%;
        }

        div.stButton > button:hover {
            color: #FF8E81 !important;
        }

        div[data-testid="stTextInput"] input {
            color: black !important;
            caret-color: black !important;
        }

        div[data-testid="stTextInput"] input::placeholder {
            color: black !important;
            font-style: italic;
        }

        div[data-testid="stTextInput"] input:focus {
            box-shadow: 10 10 10px #CA4524 !important;
        }

        div[data-testid="stTextInput"] small {
            color: black !important;
        }

        </style>
        """,
        unsafe_allow_html=True
    )

    upload_file_button, files_button, log_out_button = st.columns(3)

    with upload_file_button:
        st.markdown('<div style="text-align: center;">', unsafe_allow_html=True)
        if st.button("Upload file", use_container_width=True):
            go_to("upload")
        st.markdown('</div>', unsafe_allow_html=True)

    with files_button:
        st.markdown('<div style="text-align: center;">', unsafe_allow_html=True)
        if st.button("Your files", use_container_width=True):
            go_to("files")
        st.markdown('</div>', unsafe_allow_html=True)

    with log_out_button:
        st.markdown('<div style="text-align: center;">', unsafe_allow_html=True)
        if st.button("Log out", use_container_width=True):
            st.session_state.session = requests.Session()
            st.session_state.is_authenticated = False
            st.session_state.token = None
            go_to("home")
        st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('<hr style="border:none;height:1px;background-color:#FF8E81;margin:20px 0;">', unsafe_allow_html=True)

    query = st.text_input("Search a phrase", key="Search...")
    if query:
        st.write(f"Search for: {query}")

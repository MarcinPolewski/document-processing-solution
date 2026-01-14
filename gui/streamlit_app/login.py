import streamlit as st
from api.auth_api import login
import requests


def app(go_to):
    st.markdown(
        """
        <style>
        div.stButton > button:first-child {
            background-color: transparent !important;
            border: 1px solid #FF8E81 !important;
            border-radius: 12px;
            padding: 10px 24px;
            font-size: 16px;
            cursor: pointer;
            transition: all 0.2s ease-in-out;
        }

        div.stButton > button:first-child:hover {
            background-color: #DE5141 !important;
            border: 1px solid #DE5141 !important;
            color: black !important;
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

        div[data-testid="stTextInput"] button {
            background: transparent !important;
            border: none !important;
            box-shadow: none !important;
            color: black !important;
        }

        div[data-testid="stTextInput"] button svg {
            fill: black !important;
            stroke: black !important;
        }

        </style>
        """,
        unsafe_allow_html=True
    )

    if "session" not in st.session_state:
        st.session_state.session = requests.Session()

    if "is_logging_in" not in st.session_state:
        st.session_state.is_logging_in = False

    title_col, close_col = st.columns([10, 2])
    with title_col:
        st.title("Login")
    with close_col:
        if st.button("Close"):
            go_to("home")
            st.rerun()

    st.markdown(
        '<hr style="border:none;height:1px;background-color:#FF8E81;margin:20px 0;">',
        unsafe_allow_html=True
    )

    with st.form("login_form"):
        email = st.text_input("Email")
        password = st.text_input("Password", type="password")

        submitted = st.form_submit_button(
            "Log in",
            disabled=st.session_state.is_logging_in
        )

    if submitted:
        st.session_state.is_logging_in = True

        with st.spinner("Logging in..."):
            try:
                data = login(
                    st.session_state.session,
                    email,
                    password
                )

                st.session_state.token = data["token"]
                st.session_state.cookies = data.get("cookies")
                st.session_state.is_authenticated = True

                go_to("main")
                st.rerun()

            except Exception:
                st.error("Login failed")

            finally:
                st.session_state.is_logging_in = False

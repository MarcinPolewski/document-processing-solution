import streamlit as st
from api.auth_api import register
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

    if "is_registering" not in st.session_state:
        st.session_state.is_registering = False

    title_col, close_col = st.columns([10, 2])
    with title_col:
        st.title("Sign up")
    with close_col:
        if st.button("Close"):
            go_to("home")
            st.rerun()

    st.markdown(
        '<hr style="border:none;height:1px;background-color:#FF8E81;margin:20px 0;">',
        unsafe_allow_html=True
    )

    with st.form("register_form"):
        username = st.text_input("Username")
        email = st.text_input("Email")
        password = st.text_input("Password", type="password")

        submitted = st.form_submit_button("Sign up")

    if submitted and not st.session_state.is_registering:
        st.session_state.is_registering = True

        with st.spinner("Creating account..."):
            try:
                data = register(
                    st.session_state.session,
                    username,
                    email,
                    password
                )

                st.session_state.token = data["token"]
                st.session_state.is_authenticated = True

                go_to("home")

            except Exception:
                st.error("Registration failed")

            finally:
                st.session_state.is_registering = False

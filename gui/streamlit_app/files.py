import streamlit as st
from api.user_files_api import get_user_files
import requests
import jwt


def get_user_id_from_token():
    token = st.session_state.get("token")
    if not token:
        return None

    try:
        payload = jwt.decode(token, options={"verify_signature": False})
        user_id = payload.get("user_id") or payload.get("sub")
        return user_id
    except Exception as e:
        st.error(f"Failed to decode user_id from token: {e}")
        return None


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
        </style>
        """,
        unsafe_allow_html=True
    )

    if "session" not in st.session_state:
        st.session_state.session = requests.Session()

    user_id = get_user_id_from_token()
    st.write(user_id)
    if not user_id:
        return

    try:
        files = get_user_files(
            session=st.session_state.session,
            user_id=user_id,
            token=st.session_state.token,
            cookies=st.session_state.cookies
        )
    except Exception:
        files = []

    title, close_button = st.columns([10, 2])
    with title:
        st.title("Your files")
    with close_button:
        if st.button("Close"):
            go_to("main")

    st.markdown('<hr style="border:none;height:1px;background-color:#FF8E81;margin:20px 0;">', unsafe_allow_html=True)

    if files:
        for file in files:
            st.write(file)
            st.divider()
    else:
        st.info("No files found for this user.")

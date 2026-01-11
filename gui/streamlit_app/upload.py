import streamlit as st
from api.files_api import upload_file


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

        div[data-testid="stFileUploader"] span{
            color: black !important;
            fill: black !important;
            stroke: black !important;
        }

        div[data-testid="stFileUploader"] button {
            background-color: transparent !important;
            color: black !important;
            border: 2px solid #FF8E81 !important;
            border-radius: 12px;
            padding: 8px 16px;
            cursor: pointer;
            font-size: 16px;
            transition: all 0.2s ease-in-out;
        }

        div[data-testid="stFileUploader"] button:hover {
            background-color: #DE5141 !important;
            border: 2px solid #DE5141 !important;
            color: black !important;
        }

        div[data-testid="stFileUploader"] > label {
            color: white !important;
            font-size: 18px;
            font-weight: bold;
        }

        div[data-testid="stFileUploader"] svg {
            fill: #DE5141 !important;
            stroke: none !important;
            width: 50px;
            height: 50px;
        }

        div[data-testid="stFileUploader"] li button {
            background-color: transparent !important;
            border: 1px solid #FF8E81 !important;
            border-radius: 8px !important;
            font-size: 14px !important;
            padding: 0px !important;
            display: flex !important;
            align-items: center !important;
            justify-content: center !important;
            transition: all 0.2s ease-in-out;
        }

        div[data-testid="stFileUploader"] li button:hover {
            background-color: #DE5141 !important;
            border: 1px solid #DE5141 !important;
            border-radius: 8px !important;
            padding: 0px !important;
        }

        div[data-testid="stFileUploader"] li button:hover svg {
            fill: black !important;
            stroke: none;
        }
        </style>
        """,
        unsafe_allow_html=True
    )

    col_title, col_close = st.columns([10, 2])
    with col_title:
        st.title("Upload your files")
    with col_close:
        if st.button("Close"):
            go_to("main")

    st.markdown('<hr style="border:none;height:1px;background-color:#FF8E81;margin:20px 0;">', unsafe_allow_html=True)

    if "uploaded_file" not in st.session_state:
        st.session_state.uploaded_file = None
    if "file_uploaded" not in st.session_state:
        st.session_state.file_uploaded = False
    if "last_uploaded_file_name" not in st.session_state:
        st.session_state.last_uploaded_file_name = None

    uploaded_file = st.file_uploader("Upload file")

    if uploaded_file:
        if uploaded_file.name != st.session_state.last_uploaded_file_name:
            st.session_state.last_uploaded_file_name = uploaded_file.name
            st.session_state.file_uploaded = False

        if not st.session_state.file_uploaded:
            st.session_state.uploaded_file = uploaded_file

            add_file_placeholder = st.empty()
            if add_file_placeholder.button("Add file"):
                st.session_state.file_uploaded = True
                try:
                    upload_file(
                        st.session_state.uploaded_file,
                        st.session_state.token,
                        st.session_state.cookies
                    )
                    st.success(f"File '{st.session_state.uploaded_file.name}' added successfully!")
                    st.session_state.uploaded_file = None
                except Exception:
                    st.session_state.file_uploaded = False
                    st.error("Failed to uplad the file")

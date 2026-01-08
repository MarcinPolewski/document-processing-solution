import streamlit as st


def app(go_to):
    st.markdown(
        """
        <style>
        div.stButton > button:first-child {
            background-color: transparent !important;
            color: #F9562E !important;
            border: 1px solid #F9562E !important;
            border-radius: 12px;
            padding: 10px 24px;
            font-size: 16px;
            cursor: pointer;
            transition: all 0.2s ease-in-out;
        }

        div.stButton > button:first-child:hover {
            background-color: #F9562E !important;
            color: black !important;
        }
        </style>
        """,
        unsafe_allow_html=True
    )

    st.title("Upload your files")

    st.file_uploader("Upload file")

    st.markdown("---")
    if st.button("close"):
        go_to("main")

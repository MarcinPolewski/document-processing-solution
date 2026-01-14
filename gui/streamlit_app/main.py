import streamlit as st
import requests
from api.find_chunks_api import find_chunks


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

        div[data-testid="stNumberInput"] input {
            color: black !important;
            caret-color: black !important;
        }

        div[data-testid="stNumberInput"] input::placeholder {
            color: black !important;
            font-style: italic;
        }

        div[data-testid="stNumberInput"] button svg {
            fill: black !important;
            stroke: black !important;
        }

        div[data-testid="stNumberInput"] button:hover svg {
            fill: #FF8E81 !important;
            stroke: #FF8E81 !important;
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

    st.markdown('<hr style="border:none;height:1px;background-color:#FF8E81;margin:20px 0;">',
                unsafe_allow_html=True)

    if "searching" not in st.session_state:
        st.session_state.searching = False

    if "search_results" not in st.session_state:
        st.session_state.search_results = []

    with st.form("search_form"):
        query = st.text_input("Search a phrase")
        limit = st.number_input("Number of results", min_value=1, max_value=100, value=10)
        submitted = st.form_submit_button(
            "Search",
            disabled=st.session_state.searching
        )

    if submitted:
        st.session_state.searching = True
        st.session_state.search_results = []

        with st.spinner("Searching..."):
            try:
                result = find_chunks(
                    text_query=query,
                    token=st.session_state.token,
                    cookies=st.session_state.cookies,
                    limit=limit,
                    offset=0
                )

                st.session_state.search_results = result.get("chunks", [])

            except Exception:
                st.error("Search failed")

            finally:
                st.session_state.searching = False

        st.rerun()

    if st.session_state.search_results:
        st.subheader("Results")

        for idx, chunk in enumerate(st.session_state.search_results, start=1):
            st.markdown(f"**{idx}.** {chunk}")
            st.divider()

    elif submitted:
        st.info("No results found.")

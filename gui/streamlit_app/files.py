import streamlit as st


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
    file_list = {"file_1.pdf", "file_2.png", "file_3.png"}

    title, close_button = st.columns([10, 2])
    with title:
        st.title("Your files")
    with close_button:
        if st.button("Close"):
            go_to("main")

    st.markdown('<hr style="border:none;height:1px;background-color:#FF8E81;margin:20px 0;">', unsafe_allow_html=True)

    for file in file_list:
        st.write(file)
        st.divider()

import streamlit as st

def uploader(input_type):
    if input_type == "ZIP Upload":
        file = st.file_uploader("Upload ZIP", type=["zip"])
        return file

    elif input_type == "GitHub Link":
        url = st.text_input("Enter GitHub Repo URL")
        return url
import streamlit as st

def sidebar():
    st.sidebar.title("⚙️ Settings")
    option = st.sidebar.radio("Input Type", ["ZIP Upload", "GitHub Link"])
    return option
import streamlit as st
from app.components.sidebar import sidebar
from app.components.uploader import uploader

st.set_page_config(page_title="Repo Analyzer", layout="wide")

st.title("📂 AI Repo Analyzer")

# Sidebar
input_type = sidebar()

# Upload Section
repo_input = uploader(input_type)

if repo_input:
    st.success("Input received ✅")
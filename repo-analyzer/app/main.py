import streamlit as st
from app.components.sidebar import sidebar
from app.components.uploader import uploader

from backend.ingestion.router import handle_input
from backend.processing.loader import get_repo_structure

st.set_page_config(page_title="Repo Analyzer", layout="wide")

st.title("📂 AI Repo Analyzer")

input_type = sidebar()
repo_input = uploader(input_type)

if repo_input:
    with st.spinner("Processing repository..."):
        repo_path = handle_input(input_type, repo_input)

    if repo_path:
        st.success("Repository Ready ✅")

        files = get_repo_structure(repo_path)

        st.subheader("📁 Repo Files Preview")

        for file in files[:50]:  # limit for UI
            st.text(file)
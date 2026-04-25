import streamlit as st

# UI Components
from app.components.sidebar import sidebar
from app.components.uploader import uploader

# Backend - Ingestion & Processing
from backend.ingestion.router import handle_input
from backend.processing.loader import process_repo, load_repo_files

# Backend - Embeddings & Vector DB
from backend.embeddings.embedder import Embedder
from backend.vectorstore.vectordb import VectorDB

st.set_page_config(page_title="Repo Analyzer", layout="wide")

st.title("📂 AI Repo Analyzer")

# Sidebar input selection
input_type = sidebar()

# Upload / Input section
repo_input = uploader(input_type)

# Main Logic
if repo_input:
    with st.spinner("⚙️ Processing repository..."):
        repo_path = handle_input(input_type, repo_input)

    if repo_path:
        st.success("✅ Repository Ready")

        # -----------------------------
        # 📁 FILE STRUCTURE PREVIEW
        # -----------------------------
        st.subheader("📁 Repo Files Preview")

        files = load_repo_files(repo_path)

        if not files:
            st.warning("No valid files found.")
        else:
            for file in files[:50]:
                st.text(file["path"])

        # -----------------------------
        # 🧠 CHUNK GENERATION
        # -----------------------------
        with st.spinner("🧠 Processing files into chunks..."):
            chunks = process_repo(repo_path)

        st.subheader("🧠 Generated Chunks")

        if not chunks:
            st.warning("No chunks generated.")
        else:
            for i, c in enumerate(chunks[:10]):
                st.markdown(f"**Chunk {i+1}**")
                st.caption(f"📄 {c['file']}")
                st.code(c["chunk"][:500], language="python")

        # -----------------------------
        # 🔍 EMBEDDINGS GENERATION
        # -----------------------------
        with st.spinner("🔍 Generating embeddings..."):
            embedder = Embedder()

            texts = [c["chunk"] for c in chunks]
            metadatas = [{"file": c["file"]} for c in chunks]

            embeddings = embedder.embed(texts)

        # -----------------------------
        # 💾 STORE IN VECTOR DB
        # -----------------------------
        with st.spinner("💾 Storing in vector database..."):
            vectordb = VectorDB()
            vectordb.add_embeddings(embeddings, texts, metadatas)

        st.success("✅ Embeddings stored successfully!")

        # -----------------------------
        # 📊 DEBUG / STATS
        # -----------------------------
        st.subheader("📊 Stats")
        st.write(f"Total Files Processed: {len(files)}")
        st.write(f"Total Chunks Created: {len(chunks)}")
        st.write(f"Total Embeddings Generated: {len(embeddings)}")
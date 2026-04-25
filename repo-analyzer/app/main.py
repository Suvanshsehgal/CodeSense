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

# RAG
from backend.rag.pipeline import RAGPipeline

st.set_page_config(page_title="Repo Analyzer", layout="wide")

st.title("📂 AI Repo Analyzer")

# -----------------------------
# 🧠 SESSION STATE (IMPORTANT)
# -----------------------------
if "repo_processed" not in st.session_state:
    st.session_state.repo_processed = False

if "vectordb_ready" not in st.session_state:
    st.session_state.vectordb_ready = False

# Sidebar
input_type = sidebar()

# Upload/Input
repo_input = uploader(input_type)

# -----------------------------
# 🚀 PROCESS REPO (ONLY ONCE)
# -----------------------------
if repo_input and not st.session_state.repo_processed:

    with st.spinner("⚙️ Processing repository..."):
        repo_path = handle_input(input_type, repo_input)

    if repo_path:
        st.success("✅ Repository Ready")

        # 📁 File Preview
        st.subheader("📁 Repo Files Preview")
        files = load_repo_files(repo_path)

        if not files:
            st.warning("No valid files found.")
        else:
            for file in files[:50]:
                st.text(file["path"])

        # 🧠 Chunking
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

        # 🔍 Embeddings
        with st.spinner("🔍 Generating embeddings..."):
            embedder = Embedder()

            texts = [c["chunk"] for c in chunks]
            metadatas = [{"file": c["file"]} for c in chunks]

            embeddings = embedder.embed(texts)

        # 💾 Vector DB
        with st.spinner("💾 Storing in vector database..."):
            vectordb = VectorDB()
            vectordb.add_embeddings(embeddings, texts, metadatas)

        st.success("✅ Embeddings stored successfully!")

        # 📊 Stats
        st.subheader("📊 Stats")
        st.write(f"Total Files Processed: {len(files)}")
        st.write(f"Total Chunks Created: {len(chunks)}")
        st.write(f"Total Embeddings Generated: {len(embeddings)}")

        # Save state
        st.session_state.repo_processed = True
        st.session_state.vectordb_ready = True

# -----------------------------
# 💬 CHAT SECTION (WITH MEMORY)
# -----------------------------
if st.session_state.vectordb_ready:
    st.subheader("💬 Chat with your Repository")

    # Show previous messages
    for msg in st.session_state.chat_history:
        if msg["role"] == "user":
            st.markdown(f"**🧑 You:** {msg['content']}")
        else:
            st.markdown(f"**🤖 AI:** {msg['content']}")

    # Input
    query = st.text_input("Ask a question")

    if query:
        # Save user message
        st.session_state.chat_history.append({
            "role": "user",
            "content": query
        })

        with st.spinner("🤖 Thinking..."):
            rag = RAGPipeline()
            answer, docs = rag.ask(query, st.session_state.chat_history)

        # Save AI response
        st.session_state.chat_history.append({
            "role": "assistant",
            "content": answer
        })

        st.rerun()
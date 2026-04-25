from backend.rag.retriever import Retriever
from backend.rag.prompt_builder import build_prompt
from backend.llm.groq_client import GroqClient


class RAGPipeline:
    def __init__(self):
        self.retriever = Retriever()
        self.llm = GroqClient()

    def ask(self, query, history=None, k=5):
        """
        Main RAG pipeline:
        1. Retrieve relevant chunks
        2. Build prompt (with optional chat history)
        3. Generate answer using LLM
        """

        # -----------------------------
        # 🔍 RETRIEVAL
        # -----------------------------
        documents, metadatas = self.retriever.retrieve(query, k=k)

        # Safety fallback
        if not documents:
            return "No relevant context found in the repository.", []

        # -----------------------------
        # 🧠 PROMPT BUILDING
        # -----------------------------
        prompt = build_prompt(query, documents, history)

        # -----------------------------
        # 🤖 LLM GENERATION
        # -----------------------------
        answer = self.llm.generate(prompt)

        return answer, documents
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
        
        Returns: (answer: str, documents: list)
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
        # 🤖 LLM GENERATION (Single Response)
        # -----------------------------
        try:
            answer = self.llm.generate(prompt)
            
            # Ensure we return a clean, single response string
            if answer and isinstance(answer, str):
                # Clean the answer - remove any trailing source documents
                clean_answer = answer.strip()
                
                # Safety check: ensure no tuple stringification
                if clean_answer.startswith("(") and ", [" in clean_answer:
                    # Extract just the answer part if tuple was stringified
                    clean_answer = clean_answer.split(", [")[0].strip("('\"")
                
                return clean_answer, documents
            else:
                return "Error: Empty response from LLM.", []
                
        except Exception as e:
            return f"Error generating response: {str(e)}", []
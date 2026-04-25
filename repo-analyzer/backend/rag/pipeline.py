from backend.rag.retriever import Retriever
from backend.rag.prompt_builder import build_prompt
from backend.llm.groq_client import GroqClient

class RAGPipeline:
    def __init__(self):
        self.retriever = Retriever()
        self.llm = GroqClient()

    def ask(self, query):
        documents, _ = self.retriever.retrieve(query)

        prompt = build_prompt(query, documents)

        answer = self.llm.generate(prompt)

        return answer, documents
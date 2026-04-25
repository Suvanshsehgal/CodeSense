from backend.embeddings.embedder import Embedder
from backend.vectorstore.vectordb import VectorDB

class Retriever:
    def __init__(self):
        self.embedder = Embedder()
        self.vectordb = VectorDB()

    def retrieve(self, query, k=5):
        query_embedding = self.embedder.embed([query])[0]

        results = self.vectordb.query(query_embedding, n_results=k)

        documents = results["documents"][0]
        metadatas = results["metadatas"][0]

        return documents, metadatas
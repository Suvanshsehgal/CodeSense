import chromadb
from chromadb.config import Settings

class VectorDB:
    def __init__(self, persist_dir="data/vectorstore"):
        self.client = chromadb.Client(Settings(
            persist_directory=persist_dir,
            anonymized_telemetry=False
        ))

        self.collection = self.client.get_or_create_collection(name="repo_chunks")

    def add_embeddings(self, embeddings, documents, metadatas):
        ids = [str(i) for i in range(len(documents))]

        self.collection.add(
            embeddings=embeddings,
            documents=documents,
            metadatas=metadatas,
            ids=ids
        )

    def query(self, query_embedding, n_results=5):
        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=n_results
        )
        return results
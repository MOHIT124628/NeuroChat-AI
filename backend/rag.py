from data import documents
from embedder import Embedder
from vector_store import VectorStore

class RAG:
    def __init__(self):
        self.embedder=Embedder()
        self.store=VectorStore()

        for doc in documents:
            embedding=self.embedder.embed(doc)
            self.store.add(doc,embedding)

    def search(self,query):
        query_vec=self.embedder.embed(query)
        return self.store.search(query_vec)
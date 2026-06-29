from minsearch import VectorSearch, Index

class SearchEngine:
    def __init__(self):
        self.vector = VectorSearch()
        self.text = Index(text_fields=["content"])

    def index(self, chunks, vectors):
        for chunk, vec in zip(chunks, vectors):
            doc = {
                "filename": chunk["filename"],
                "content": chunk["content"],
                "start": chunk["start"],
            }
            self.vector.add(doc, vec)
            self.text.add(doc)

    def vector_search(self, query, k=5):
        return self.vector.search(query, k=k)

    def text_search(self, query, k=5):
        return self.text.search(query, k=k)

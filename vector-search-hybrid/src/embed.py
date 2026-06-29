from embedder import Embedder

class EmbeddingModel:
    def __init__(self):
        self.model = Embedder()

    def encode(self, text):
        return self.model.encode(text)

    def encode_batch(self, texts):
        return self.model.encode_batch(texts)

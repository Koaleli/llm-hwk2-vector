from src.ingest import load_documents, chunk_docs
from src.embed import EmbeddingModel
from src.search import SearchEngine
from src.hybrid import rrf

def main():
    print("Loading data...")
    docs = load_documents()
    chunks = chunk_docs(docs)

    print("Embedding...")
    model = EmbeddingModel()
    texts = [c["content"] for c in chunks]
    vectors = model.encode_batch(texts)

    print("Indexing...")
    engine = SearchEngine()
    engine.index(chunks, vectors)

    query = input("\nEnter your query: ")

    v_results = engine.vector_search(query)
    t_results = engine.text_search(query)

    h_results = rrf([v_results, t_results])

    print("\n=== HYBRID RESULTS ===")
    for r in h_results:
        print(r["filename"])

if __name__ == "__main__":
    main()

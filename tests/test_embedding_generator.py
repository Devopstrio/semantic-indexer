from src.embeddings.embedding_generator import MultiModelEmbeddingGenerator

def test_embedding_generator():
    gen = MultiModelEmbeddingGenerator()
    chunks = [{"chunk_id": "c1", "text": "Hello world"}]
    res = gen.generate_embeddings(chunks)
    assert len(res) == 1
    assert res[0]["dimension"] == 1536

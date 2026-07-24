from src.chunkers.semantic_chunker import SemanticChunker

def test_semantic_chunking():
    chunker = SemanticChunker()
    text = "word " * 1000
    res = chunker.chunk_text_stream(text, chunk_size=200, overlap=20)
    assert res["chunk_count"] > 1
    assert res["chunks"][0]["token_count"] == 200

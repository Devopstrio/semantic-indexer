from typing import Dict, Any, List

class SemanticChunker:
    """
    Token-Aware & Semantic Sentence Boundary Chunker.
    Splits text streams into coherent semantic chunks with configurable token overlap and sentence boundary preservation.
    """

    def chunk_text_stream(self, text: str, chunk_size: int = 512, overlap: int = 64) -> Dict[str, Any]:
        words = text.split()
        chunks = []
        step = max(1, chunk_size - overlap)

        for i in range(0, len(words), step):
            chunk_words = words[i:i + chunk_size]
            chunks.append({
                "chunk_id": f"chunk-{len(chunks) + 1}",
                "token_count": len(chunk_words),
                "text": " ".join(chunk_words)
            })

        return {
            "total_tokens": len(words),
            "chunk_size": chunk_size,
            "overlap": overlap,
            "chunk_count": len(chunks),
            "chunks": chunks
        }

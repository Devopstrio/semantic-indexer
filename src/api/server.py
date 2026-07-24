from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import Dict, Any, List, Optional

from src.parsers.multi_format_parser import MultiFormatParser
from src.chunkers.semantic_chunker import SemanticChunker
from src.embeddings.embedding_generator import MultiModelEmbeddingGenerator
from src.indexing.hnsw_vector_indexer import HNSWVectorIndexer
from src.config import config

app = FastAPI(
    title="Semantic Indexer REST API Server",
    description="Enterprise Multi-Modal Semantic Chunking, AST Code Parsing & HNSW Indexing Control Plane",
    version="1.0.0"
)

parser = MultiFormatParser()
chunker = SemanticChunker()
embedding_gen = MultiModelEmbeddingGenerator()
hnsw_indexer = HNSWVectorIndexer()


class HealthResponse(BaseModel):
    status: str
    service: str
    chunk_size: int
    vector_dimension: int
    hnsw_m: int
    supported_formats: List[str]


class ProcessDocumentRequest(BaseModel):
    file_name: str = Field(..., example="cloud_architecture.pdf")
    file_format: str = Field(..., example="pdf")
    content: str = Field(..., example="Enterprise semantic indexer pipelines split text into token-aware chunks.")
    collection_name: Optional[str] = Field("enterprise-knowledge-base", example="enterprise-knowledge-base")
    chunk_size: Optional[int] = Field(512, example=512)
    overlap: Optional[int] = Field(64, example=64)


@app.get("/healthz", response_model=HealthResponse)
def health_check():
    return HealthResponse(
        status="healthy",
        service=config.app_name,
        chunk_size=config.default_chunk_size,
        vector_dimension=config.vector_dimension,
        hnsw_m=config.hnsw_m,
        supported_formats=config.supported_formats
    )


@app.post("/v1/indexer/process-document")
def process_and_index_document(request: ProcessDocumentRequest):
    """
    Parses document, executes semantic token chunking, generates embeddings, and syncs to HNSW vector index.
    """
    parsed = parser.parse_document(file_name=request.file_name, file_format=request.file_format, content=request.content)
    if parsed.get("status") == "ERROR":
        raise HTTPException(status_code=400, detail=parsed["reason"])

    chunked = chunker.chunk_text_stream(
        text=request.content,
        chunk_size=request.chunk_size or config.default_chunk_size,
        overlap=request.overlap or config.default_chunk_overlap
    )

    embedded = embedding_gen.generate_embeddings(chunks=chunked["chunks"])
    indexed = hnsw_indexer.sync_to_hnsw_index(
        collection_name=request.collection_name or "enterprise-knowledge-base",
        embedded_chunks=embedded
    )

    return {
        "file_name": request.file_name,
        "parser_meta": parsed,
        "chunker_meta": {
            "total_tokens": chunked["total_tokens"],
            "chunk_count": chunked["chunk_count"]
        },
        "indexer_meta": indexed
    }

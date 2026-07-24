import os
from pydantic import BaseModel, Field
from typing import List

class IndexerConfig(BaseModel):
    """
    Central Configuration for Semantic Indexer Engine.
    Configures chunk sizes, token boundaries, vector dimensions, and HNSW graph parameters.
    """
    app_name: str = Field("Semantic Indexer Control Plane", description="Semantic Indexer Application Name")
    environment: str = Field(default_factory=lambda: os.getenv("ENVIRONMENT", "production"))
    debug: bool = Field(default_factory=lambda: os.getenv("DEBUG", "false").lower() == "true")
    
    # Chunking Hyperparameters
    default_chunk_size: int = Field(512, description="Target chunk size in tokens")
    default_chunk_overlap: int = Field(64, description="Overlap tokens between adjacent chunks")
    vector_dimension: int = Field(1536, description="Embedding vector dimensionality")
    
    # HNSW Index Parameters
    hnsw_m: int = Field(16, description="HNSW graph max links per node")
    hnsw_ef_construction: int = Field(200, description="HNSW construction build precision")
    
    # Supported Parsers
    supported_formats: List[str] = Field(["pdf", "docx", "markdown", "python_ast", "typescript_ast"])

config = IndexerConfig()

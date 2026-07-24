# Semantic Indexer Architecture

The **Semantic Indexer Control Plane** provides multi-format document parsing (PDF, DOCX, Markdown, Python/TS AST), token-aware semantic sentence boundary chunking, multi-model embedding generation, and high-throughput HNSW vector database indexing across Qdrant and OpenSearch clusters.

![Semantic Indexer Architecture](images/architecture_diagram.jpg)

## System Architecture & Workflow

```mermaid
flowchart TD
    Client[Document Pipeline / Ingestion Worker] -->|1. Submit Document Content| API[Semantic Indexer REST API]
    
    subgraph Indexer Processing Core
        API --> Parser[Multi-Format & AST Code Parser]
        API --> Chunker[Semantic & Token-Aware Chunker]
        API --> Embedder[Multi-Model Embedding Generator]
        API --> Indexer[HNSW Vector Indexing Sync Engine]
        
        Parser --> VectorPayload[Parsed Sections & Code AST]
        Chunker --> VectorPayload
        Embedder --> VectorPayload
        Indexer --> VectorPayload
    end

    Indexer --> Qdrant[Qdrant Distributed HNSW Vector Cluster]
    Embedder --> GPUWorkers[NVIDIA A10G Batch GPU Worker Nodes]
    
    API -->|2. Provision Vector DB & GPU Workers| IaC[Terraform Qdrant HNSW Cluster & GPU Node Pool]
```

## Component Breakdown

1. **Semantic Indexer REST API (`src/api/server.py`)**
   - Exposes REST endpoints (`/healthz`, `/v1/indexer/process-document`).

2. **Multi-Format & AST Code Parser (`src/parsers/multi_format_parser.py`)**
   - Parses unstructured PDFs, Word documents, Markdown files, and source code Abstract Syntax Trees (ASTs).

3. **Token-Aware & Semantic Chunker (`src/chunkers/semantic_chunker.py`)**
   - Splits continuous text into token-bounded semantic chunks ($N=512$ tokens, $O=64$ token overlap) while preserving sentence integrity.

4. **Multi-Model Embedding Generator (`src/embeddings/embedding_generator.py`)**
   - Encodes text chunks into normalized 1536-dimensional dense vector embeddings using target models (`text-embedding-3-large`).

5. **HNSW Vector Indexer Engine (`src/indexing/hnsw_vector_indexer.py`)**
   - Synchronizes vectors into Qdrant/OpenSearch vector indices configured with optimal HNSW graph parameters ($M=16, efConstruction=200$).

6. **Infrastructure IaC (`terraform/`)**
   - `qdrant_hnsw_cluster/`: Multi-AZ Qdrant EKS node pool module (`r6i.2xlarge`) for memory-pinned HNSW graphs.
   - `embedding_worker_nodes/`: GPU-accelerated node pool (`g5.2xlarge`) for high-speed batch vector embedding generation.

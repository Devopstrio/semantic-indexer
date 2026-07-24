<div align="center">

<img src="https://raw.githubusercontent.com/Devopstrio/.github/main/assets/Browser_logo.png" height="90" alt="Devopstrio Logo" />

# Semantic Indexer

### Enterprise Multi-Modal Semantic Chunking, AST Code Parsing & HNSW Indexing Control Plane

**Multi-Format Document Parsing • AST Code Chunking • Token-Aware Boundary Chunker • HNSW Vector Sync** 

[![Semantic Indexer](https://img.shields.io/badge/Platform-Semantic_Indexer-7B42F6?style=for-the-badge&labelColor=000000)](https://devopstrio.co.uk/)
[![HNSW Vector](https://img.shields.io/badge/Vector_DB-Qdrant_HNSW_Graph-0A66C2?style=for-the-badge&labelColor=000000)](https://devopstrio.co.uk/)
[![Infrastructure](https://img.shields.io/badge/IaC-Terraform_Qdrant_GPU-623CE4?style=for-the-badge&labelColor=000000)](https://devopstrio.co.uk/)
[![AST Parsing](https://img.shields.io/badge/Parsing-Multi_Modal_AST_Code-success?style=for-the-badge&labelColor=000000)](https://devopstrio.co.uk/)

</div>

---

## 🏛️ Strategic Executive Overview & Indexing Vision

**Semantic Indexer** is an enterprise data ingestion and vector indexing control plane designed to transform unstructured documents (PDF, DOCX, Markdown) and source code repositories (Python, TypeScript ASTs) into high-dimensional vector embeddings.

Naive character-based fixed chunking causes mid-sentence context breaks and corrupts source code syntax. This repository solves indexing degradation through **Multi-Format AST Parsing**, **Token-Aware Semantic Sentence Boundary Chunking**, **Multi-Model Embedding Generation**, and **HNSW Graph Index Synchronization**.

![Semantic Indexer Architecture](docs/images/architecture_diagram.jpg)

---

## 🔄 End-to-End Ingestion Processing Workflow

```mermaid
flowchart TD
    A[Document Pipeline / Ingestion Worker] -->|1. Submit Document Content| B[Semantic Indexer REST API]
    
    subgraph Indexer Processing Core
        B --> C[Multi-Format & AST Code Parser]
        B --> D[Semantic & Token-Aware Chunker]
        B --> E[Multi-Model Embedding Generator]
        B --> F[HNSW Vector Indexing Sync Engine]
        
        C --> G[Parsed Sections & Code AST]
        D --> G
        E --> G
        F --> G
    end

    F --> H[Qdrant Distributed HNSW Vector Cluster]
    E --> I[NVIDIA A10G Batch GPU Worker Nodes]
    
    B -->|2. Provision Vector DB & GPU Workers| J[Terraform Qdrant HNSW Cluster & GPU Node Pool]
```

---

## 💎 Core Capabilities & Deep Feature Analysis

### 1. 📄 Multi-Format & AST Code Parser (`src/parsers/`)
* **Multi-Modal Support**: Extracts structured text from PDFs, Word documents, Markdown files, and source code Abstract Syntax Trees (Python & TypeScript ASTs).

### 2. ✂️ Token-Aware Semantic Chunker (`src/chunkers/`)
* **Context Preservation**: Bounds chunk sizes by token length ($N=512$) with configurable overlap ($O=64$), guaranteeing that sentence boundaries and code functions are not truncated mid-thought.

### 3. 🧬 Multi-Model Embedding Pipeline (`src/embeddings/`)
* **Dense Representation**: Transforms raw chunks into normalized 1536-dimensional dense vectors using frontier embedding models (`text-embedding-3-large`).

### 4. ⚡ HNSW Graph Indexing Engine (`src/indexing/`)
* **Sub-Millisecond Search**: Synchronizes dense vectors into Qdrant HNSW graphs with optimized index parameters ($M=16, efConstruction=200$) for sub-millisecond nearest neighbor lookup.

---

## 📂 Repository Directory & Component Structure

```
semantic-indexer/
├── .github/
│   └── workflows/
│       └── ci.yml               # Automated CI pipeline
├── docs/
│   ├── ARCHITECTURE.md          # Comprehensive architectural specification
│   ├── deployment-guide.md      # Step-by-step deployment guide
│   └── images/
│       └── architecture_diagram.jpg # High-resolution architecture visual
├── src/
│   ├── config.py                # Indexer settings & HNSW parameters
│   ├── parsers/
│   │   └── multi_format_parser.py # Multi-format & AST code parser
│   ├── chunkers/
│   │   └── semantic_chunker.py  # Token-aware semantic sentence chunker
│   ├── embeddings/
│   │   └── embedding_generator.py # Multi-model vector embedding generator
│   ├── indexing/
│   │   └── hnsw_vector_indexer.py # HNSW vector indexing sync engine
│   └── api/
│       └── server.py            # Semantic Indexer FastAPI Gateway
├── terraform/
│   ├── qdrant_hnsw_cluster/
│   │   ├── main.tf              # Distributed Qdrant HNSW module
│   │   ├── variables.tf         # Module variables
│   │   └── outputs.tf           # Module outputs
│   └── embedding_worker_nodes/
│       ├── main.tf              # GPU worker node pool module
│       ├── variables.tf         # Module variables
│       └── outputs.tf           # Module outputs
├── tests/
│   ├── test_multi_format_parser.py # Parser unit tests
│   ├── test_semantic_chunker.py # Chunker unit tests
│   ├── test_embedding_generator.py # Embedding generator unit tests
│   ├── test_hnsw_vector_indexer.py # HNSW indexer unit tests
│   └── test_api_server.py       # API server integration tests
├── Dockerfile                   # Production container definition
├── docker-compose.yml           # Container orchestration definition
├── requirements.txt             # Python dependencies
├── pytest.ini                   # Pytest environment config
└── README.md                    # Project documentation
```

---

## 📊 Chunking Strategy Matrix

| Strategy | Naive Fixed Chunking | Semantic Indexer Platform |
| :--- | :---: | :---: |
| **Sentence Boundaries** | ❌ (Mid-Sentence Truncation) | ✅ **Sentence-Boundary Preserved** |
| **Source Code Parsing** | ❌ (Corrupts Code Syntax) | ✅ **AST Function & Class Aware** |
| **Overlap Management** | Static Character Overlap | ✅ **Token-Aware Overlap ($O=64$)** |
| **Indexing Speed** | Slow Single-Thread | ✅ **GPU-Accelerated Batch Embeddings** |
| **Vector Index Performance** | Basic Flat Index | ✅ **Qdrant HNSW Graph ($M=16$)** |

---

## 🚀 Quick Start & Deployment Guide

### 1. Local Installation

```bash
# Clone repository
git clone https://github.com/Devopstrio/semantic-indexer.git
cd semantic-indexer

# Install dependencies
pip install -r requirements.txt
```

### 2. Running the Indexer Gateway Server

```bash
uvicorn src.api.server:app --host 0.0.0.0 --port 8000
```

### 3. Process & Index Document

```bash
curl -X POST "http://localhost:8000/v1/indexer/process-document" \
     -H "Content-Type: application/json" \
     -d '{
       "file_name": "cloud_architecture.pdf",
       "file_format": "pdf",
       "content": "Enterprise semantic indexer pipelines split text into token-aware chunks.",
       "collection_name": "enterprise-knowledge-base",
       "chunk_size": 512,
       "overlap": 64
     }'
```

### 4. Running Automated Test Suite

```bash
pytest -v tests/
```

<div align="center">

<sub>&copy; 2026 Devopstrio &mdash; Engineering Uninterrupted Global Workforce Productivity.</sub>

</div>

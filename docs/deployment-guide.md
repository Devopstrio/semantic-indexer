# Deployment Guide: Semantic Indexer

This guide covers deployment procedures for the Semantic Indexer control plane, Qdrant HNSW vector database, and GPU worker nodes.

## 1. Local Development Setup

```bash
# Clone repository
git clone https://github.com/Devopstrio/semantic-indexer.git
cd semantic-indexer

# Create Python virtual environment
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run pytest test suite
python -m pytest -v tests/

# Launch Semantic Indexer API Server
uvicorn src.api.server:app --reload --host 0.0.0.0 --port 8000
```

## 2. Docker Container Deployment

```bash
# Build and run API server stack
docker-compose up -d --build

# Verify server health status
curl http://localhost:8000/healthz
```

## 3. Terraform Qdrant & GPU Node Provisioning

```bash
# Deploy Qdrant Distributed HNSW Vector Cluster
cd terraform/qdrant_hnsw_cluster
terraform init && terraform apply -auto-approve

# Deploy Embedding GPU Worker Node Pool
cd ../embedding_worker_nodes
terraform init && terraform apply -auto-approve
```

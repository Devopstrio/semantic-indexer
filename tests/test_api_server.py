from fastapi.testclient import TestClient
from src.api.server import app

client = TestClient(app)

def test_healthz():
    res = client.get("/healthz")
    assert res.status_code == 200
    data = res.json()
    assert data["status"] == "healthy"
    assert data["chunk_size"] == 512

def test_process_document():
    payload = {
        "file_name": "architecture.pdf",
        "file_format": "pdf",
        "content": "Enterprise semantic indexer document content for vector search.",
        "collection_name": "knowledge-base",
        "chunk_size": 256,
        "overlap": 32
    }
    res = client.post("/v1/indexer/process-document", json=payload)
    assert res.status_code == 200
    data = res.json()
    assert data["indexer_meta"]["status"] == "HNSW_INDEXED_AND_SYNCED"

from src.indexing.hnsw_vector_indexer import HNSWVectorIndexer

def test_hnsw_sync():
    indexer = HNSWVectorIndexer()
    chunks = [{"chunk_id": "c1", "vector_preview": [0.1, -0.2]}]
    res = indexer.sync_to_hnsw_index("test-collection", chunks)
    assert res["status"] == "HNSW_INDEXED_AND_SYNCED"
    assert res["hnsw_config"]["m"] == 16

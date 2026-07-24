output "node_group_arn" {
  description = "Qdrant HNSW Node Group ARN"
  value       = aws_eks_node_group.qdrant_hnsw_nodes.arn
}

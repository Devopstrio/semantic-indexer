output "node_group_arn" {
  description = "Embedding Worker Node Group ARN"
  value       = aws_eks_node_group.embedding_worker_nodes.arn
}

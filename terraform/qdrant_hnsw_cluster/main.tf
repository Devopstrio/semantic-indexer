# Qdrant Distributed HNSW Vector Database Cluster Module
terraform {
  required_version = ">= 1.5.0"
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}

provider "aws" {
  region = var.aws_region
}

resource "aws_eks_node_group" "qdrant_hnsw_nodes" {
  cluster_name    = var.cluster_name
  node_group_name = "qdrant-hnsw-vector-nodes"
  node_role_arn   = var.node_role_arn
  subnet_ids      = var.subnet_ids

  instance_types = ["r6i.2xlarge"] # High memory instances for HNSW graph pinning

  scaling_config {
    desired_size = 3
    max_size     = 12
    min_size     = 3
  }
}

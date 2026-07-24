# GPU Worker Node Pool for Ingestion Embedding Generation Module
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

resource "aws_eks_node_group" "embedding_worker_nodes" {
  cluster_name    = var.cluster_name
  node_group_name = "embedding-gpu-worker-nodes"
  node_role_arn   = var.node_role_arn
  subnet_ids      = var.subnet_ids

  instance_types = ["g5.2xlarge"] # NVIDIA A10G GPU instances for embedding inference

  scaling_config {
    desired_size = 2
    max_size     = 8
    min_size     = 1
  }
}

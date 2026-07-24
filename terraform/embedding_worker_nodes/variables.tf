variable "aws_region" {
  type    = string
  default = "us-east-1"
}

variable "cluster_name" {
  type    = string
  default = "eks-devopstrio-indexer-prod"
}

variable "node_role_arn" {
  type    = string
  default = "arn:aws:iam::123456789012:role/EKSIndexerWorkerRole"
}

variable "subnet_ids" {
  type    = list(string)
  default = ["subnet-0123456789abcdef0", "subnet-0fe0123456789abcd"]
}

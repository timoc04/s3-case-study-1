output "cluster_name" {
  description = "Name of the CS3 EKS cluster."
  value       = aws_eks_cluster.main.name
}

output "node_group_name" {
  description = "Name of the managed worker node group."
  value       = aws_eks_node_group.main.node_group_name
}
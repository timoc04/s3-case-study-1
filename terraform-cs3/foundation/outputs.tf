output "vpc_id" {
  value = aws_vpc.main.id
}

output "public_subnet_ids" {
  value = [aws_subnet.public_a.id, aws_subnet.public_b.id]
}

output "application_subnet_ids" {
  value = [aws_subnet.web_a.id, aws_subnet.web_b.id]
}

output "backend_security_group_id" {
  value = aws_security_group.backend.id
}

output "database_endpoint" {
  value = aws_db_instance.main.address
}

output "database_name" {
  value = aws_db_instance.main.db_name
}
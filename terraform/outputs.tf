output "vpc_id" {
  value = aws_vpc.main.id
}

output "ec2_instance_id" {
  value = try(aws_instance.app[0].id, null)
}

output "ec2_public_ip" {
  value = try(aws_instance.app[0].public_ip, null)
}

output "rds_endpoint" {
  description = "Private endpoint; reachable only from inside the VPC."
  value       = aws_db_instance.mysql.address
}

output "rds_port" {
  value = aws_db_instance.mysql.port
}

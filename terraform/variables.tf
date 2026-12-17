variable "aws_region" {
  description = "AWS region. Mumbai is close to Ahmednagar."
  type        = string
  default     = "ap-south-1"
}

variable "environment" {
  type    = string
  default = "dev"
}

variable "vpc_cidr" {
  type    = string
  default = "10.20.0.0/16"
}

variable "instance_type" {
  description = "Keep small for a learning environment; check current AWS pricing."
  type        = string
  default     = "t3.micro"
}

variable "db_instance_class" {
  description = "Small development database class; check regional availability and pricing."
  type        = string
  default     = "db.t3.micro"
}

variable "db_name" {
  type    = string
  default = "alhadi_hospital"
}

variable "db_username" {
  type    = string
  default = "alhadi_admin"
}

variable "db_password" {
  description = "Set via TF_VAR_db_password or a secrets workflow. Never commit this value."
  type        = string
  sensitive   = true
  nullable    = false
}

variable "db_allocated_storage" {
  type    = number
  default = 20
}

variable "enable_ec2" {
  description = "Create a small EC2 management/application host for the first lab stage."
  type        = bool
  default     = true
}

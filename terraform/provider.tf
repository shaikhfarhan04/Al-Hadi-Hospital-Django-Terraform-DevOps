provider "aws" {
  region = var.aws_region

  default_tags {
    tags = {
      Project     = "al-hadi-hospital"
      Environment = var.environment
      ManagedBy   = "Terraform"
    }
  }
}

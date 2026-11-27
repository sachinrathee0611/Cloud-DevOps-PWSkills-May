terraform {
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "6.64.0"
    }
  }
}

provider "aws" {
  region = "us-east-1"
}

# Creating an S3 bucket when the name is stored in a variable
resource "aws_s3_bucket" "bucket_1" {
  bucket = var.bucket_name

  tags = {
    Name        = "My PW bucket"
    Environment = "Dev"
  }
}

# Implementing versioning on the S3 bucket
resource "aws_s3_bucket_versioning" "versioning" {
  bucket = aws_s3_bucket.bucket_1.id
  versioning_configuration {
    status = "Enabled"
  }
}
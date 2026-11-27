terraform {
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "6.64.0"
    }
  }

  backend "s3" {
    bucket = "pwclass-tf-state-bucket-56789"
    key = "s3/terraform.tfstate"
    dynamodb_table = "teraform-locks"
    encrypt = true
    region = "us-east-1"
    
  }
 }

provider "aws" {
  region = "us-east-1"
}

resource "aws_s3_bucket" "bucket_1" {
  bucket = "hggstf-76w-dhd"

  tags = {
    Name        = "My PW bucket2"
    Environment = "Dev"
  }
}

resource "aws_s3_bucket" "bucket_2" {
  bucket = "hggstf-76w-call"

  tags = {
    Name        = "My PW bucket3"
    Environment = "Dev"
  }
}

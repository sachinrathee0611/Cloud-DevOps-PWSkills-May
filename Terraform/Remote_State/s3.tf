# Creating an S3 bucket when the name is stored in a variable
resource "aws_s3_bucket" "tf_state" {
  bucket = "pwclass-tf-state-bucket-56789"

  tags = {
    Name        = "Terraform State Bucket"
    Environment = "Dev"
  }
}

# Implementing versioning on the S3 bucket
resource "aws_s3_bucket_versioning" "versioning" {
  bucket = aws_s3_bucket.tf_state.id
  versioning_configuration {
    status = "Enabled"
  }
}
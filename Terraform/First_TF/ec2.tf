resource "aws_instance" "PW_Instance" {
    ami = "ami-0b6d9d3d33ba97d99"
    instance_type = "t3.small"
    tags = {
    Name = "PW_Instance"
  }
  
}
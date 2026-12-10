resource "terraform_data" "bucket" {
  input = {
    bucket_name = var.bucket_name
    region      = "us-east-1"
  }

  triggers_replace = var.bucket_name

  provisioner "local-exec" {
    command = "aws s3api create-bucket --bucket \"$BUCKET\" --region \"$REGION\""

    environment = {
      BUCKET = self.input.bucket_name
      REGION = self.input.region
    }
  }

  provisioner "local-exec" {
    when = destroy

    command = "aws s3 rm \"s3://$BUCKET\" --recursive --region \"$REGION\" && aws s3api delete-bucket --bucket \"$BUCKET\" --region \"$REGION\""

    environment = {
      BUCKET = self.input.bucket_name
      REGION = self.input.region
    }
  }
}

resource "aws_s3_object" "etl_script" {
  bucket      = var.bucket_name
  key         = "scripts/etl.py"
  source      = "${path.module}/../job/etl.py"
  source_hash = filemd5("${path.module}/../job/etl.py")

  depends_on = [terraform_data.bucket]
}

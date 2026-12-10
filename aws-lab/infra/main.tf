resource "aws_glue_catalog_database" "mercadofacil" {
  name = replace(var.project_name, "-", "_")
}

resource "aws_glue_job" "etl" {
  depends_on = [aws_s3_object.etl_script]

  name              = "${var.project_name}-etl"
  role_arn          = var.lab_role_arn
  glue_version      = "4.0"
  worker_type       = var.worker_type
  number_of_workers = var.number_of_workers
  timeout           = 30
  max_retries       = 0

  command {
    name            = "glueetl"
    script_location = "s3://${var.bucket_name}/scripts/etl.py"
    python_version  = "3"
  }

  default_arguments = {
    "--job-language"                     = "python"
    "--enable-metrics"                   = "true"
    "--enable-continuous-cloudwatch-log" = "true"
    "--TempDir"                          = "s3://${var.bucket_name}/temp/"
    "--input_path"                       = "s3://${var.bucket_name}/raw/"
    "--output_path"                      = "s3://${var.bucket_name}/"
  }

  execution_property {
    max_concurrent_runs = 1
  }
}

resource "aws_glue_crawler" "gold" {
  depends_on = [terraform_data.bucket]

  name          = "${var.project_name}-crawler"
  database_name = aws_glue_catalog_database.mercadofacil.name
  role          = var.lab_role_arn

  s3_target {
    path = "s3://${var.bucket_name}/gold/"
  }

  schema_change_policy {
    delete_behavior = "LOG"
    update_behavior = "UPDATE_IN_DATABASE"
  }
}

output "bucket_name" {
  description = "Nome do bucket S3"
  value       = var.bucket_name
}

output "glue_database_name" {
  description = "Banco do Glue Data Catalog"
  value       = aws_glue_catalog_database.mercadofacil.name
}

output "glue_job_name" {
  description = "Nome do Glue Job"
  value       = aws_glue_job.etl.name
}

output "glue_crawler_name" {
  description = "Nome do Glue Crawler"
  value       = aws_glue_crawler.gold.name
}

output "gold_path" {
  description = "Caminho da camada Gold"
  value       = "s3://${var.bucket_name}/gold/"
}

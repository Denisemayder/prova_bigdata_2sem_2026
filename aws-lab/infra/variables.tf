variable "bucket_name" {
  description = "Nome globalmente unico do bucket S3"
  type        = string
}

variable "lab_role_arn" {
  description = "ARN da LabRole existente no Learner Lab"
  type        = string
}

variable "project_name" {
  description = "Identificador dos recursos do projeto"
  type        = string
  default     = "mercadofacil-6325028"
}

variable "number_of_workers" {
  description = "Quantidade de workers do Glue Job"
  type        = number
  default     = 2
}

variable "worker_type" {
  description = "Tipo de worker do Glue Job"
  type        = string
  default     = "G.1X"
}

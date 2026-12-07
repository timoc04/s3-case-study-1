variable "application_subnet_ids" {
  description = "IDs of the two private application subnets from the CS3 foundation."
  type        = list(string)

  validation {
    condition     = length(distinct(var.application_subnet_ids)) == 2 && length(var.application_subnet_ids) == 2
    error_message = "Provide exactly two different application subnet IDs."
  }
}

variable "admin_cidr" {
  description = "Public IPv4 address of the administrator, expressed as a /32 CIDR."
  type        = string

  validation {
    condition     = can(cidrnetmask(var.admin_cidr)) && endswith(var.admin_cidr, "/32")
    error_message = "Provide a single public IPv4 address with a /32 suffix."
  }
}
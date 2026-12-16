# Private blob workload · validation plan

```mermaid
flowchart TD
  V[Virtual network] --> S[Endpoint subnet]
  V --> L[DNS zone link]
  L --> Z[Private blob DNS zone]
  S --> E[Blob private endpoint]
  E --> Z
  E --> A[Storage account]
```

Use an isolated, authorized subscription. Review the AzureRM version, pin the provider lock file, use protected remote state and choose a unique storage name. The sample declares no data-plane role grants and no hosted application. Applying a template can incur costs. Never upload plans to a public repository.

```sh
cd infra
terraform init -backend=false
terraform validate
```

For an existing private plan in the repository root, convert it using the matching Terraform version in the initialized working directory, keeping both files private. Run from the root on a POSIX host.

```sh
umask 077
mkdir -p local
terraform -chdir=infra show -json ../local/review.tfplan >local/plan.json
python run.py local/plan.json --require-clear
```

Before rollout, confirm DNS from the authorized subnet, effective data roles, client compatibility and a tested recovery owner. Verify a read of fictional data from an approved client and rejection outside the allowed boundary. On failure, pause the migration and restore the last reviewed configuration through a new plan. Treat stateful replacements as separate decisions.

[Provider documentation](https://registry.terraform.io/providers/hashicorp/azurerm/latest/docs/resources/storage_account) · [Azure private endpoints](https://learn.microsoft.com/azure/storage/common/storage-private-endpoints)

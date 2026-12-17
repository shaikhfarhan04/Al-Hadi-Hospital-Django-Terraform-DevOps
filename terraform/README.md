# Al-Hadi Hospital - AWS infrastructure (Phase 1)

This Terraform configuration creates a small learning environment in `ap-south-1`:
- One VPC with two public subnets and two private database subnets
- Internet Gateway and public routing
- One small Amazon Linux 2023 EC2 host with SSM access (no inbound SSH rule)
- One private, encrypted Amazon RDS for MySQL database
- Security group rule allowing TCP/3306 only from the EC2 security group
- RDS automated backups retained for one day

It intentionally does **not** expose MySQL to the internet and does not open the Django application port yet. We will add the application entry point and deployment configuration in later stages.

## Prerequisites

1. An AWS account with billing alerts enabled.
2. AWS CLI v2 configured with an IAM Identity Center (AWS SSO) profile or another least-privilege identity.
3. Terraform CLI >= 1.6.
4. Permission to create VPC, EC2, IAM role/profile, security groups, and RDS resources.

Do not use the AWS root account for daily work. Do not share AWS credentials in chat.

## Windows PowerShell - first deployment

Run from this `terraform` directory.

```powershell
aws --version
aws sso login --profile alhadi-dev
aws sts get-caller-identity --profile alhadi-dev

terraform init
terraform fmt -recursive
terraform validate

$secure = Read-Host "Enter a strong temporary RDS password" -AsSecureString
$ptr = [Runtime.InteropServices.Marshal]::SecureStringToBSTR($secure)
$env:TF_VAR_db_password = [Runtime.InteropServices.Marshal]::PtrToStringBSTR($ptr)
$env:AWS_PROFILE = "alhadi-dev"

terraform plan -out=tfplan
# Review the plan carefully. It creates billable AWS resources.
terraform apply tfplan

terraform output
Remove-Item Env:TF_VAR_db_password
```

If your AWS profile has a different name, replace `alhadi-dev`.

## macOS/Linux equivalent

```bash
aws sso login --profile alhadi-dev
aws sts get-caller-identity --profile alhadi-dev
terraform init
terraform fmt -recursive
terraform validate
read -s TF_VAR_db_password
export TF_VAR_db_password
export AWS_PROFILE=alhadi-dev
terraform plan -out=tfplan
terraform apply tfplan
unset TF_VAR_db_password
```

## Connect to EC2 using Session Manager

```bash
aws ssm start-session --target <ec2_instance_id> --region ap-south-1 --profile alhadi-dev
```

The instance has no inbound SSH access. SSM agent and the attached `AmazonSSMManagedInstanceCore` role provide shell access. The EC2 host is in a public subnet and has outbound internet access for this initial lab. We can move it to private subnets behind an ALB/NAT or VPC endpoints in a later hardening stage.

## Database connection values

Get the endpoint with:

```bash
terraform output -raw rds_endpoint
```

Use these values in the Django `.env` file on the EC2 host (never commit `.env`):

```dotenv
DB_ENGINE=mysql
MYSQL_DATABASE=alhadi_hospital
MYSQL_USER=alhadi_admin
MYSQL_PASSWORD=<set-securely-on-the-server>
MYSQL_HOST=<terraform-rds-endpoint>
MYSQL_PORT=3306
DJANGO_DEBUG=false
```

The RDS instance is private. It can only be reached from the EC2 security group inside this VPC. Do not change `publicly_accessible` to true and do not add `0.0.0.0/0` to the database security group.

## State and secrets warning

Terraform's local state file can contain sensitive infrastructure values, including the database password. Keep `terraform.tfstate`, `tfplan`, `.terraform/`, and all real `.tfvars` files private. They are excluded by `.gitignore`; never upload them to GitHub. Before team/production use, migrate state to a dedicated encrypted S3 backend with locking and restricted IAM access.

## Cost and cleanup

EC2, RDS, EBS, storage, snapshots, data transfer, and public IPv4 can incur charges. The selected instance classes and availability vary by region and AWS account. Check the AWS Pricing Calculator and current Free Tier eligibility before applying. This is a learning/dev baseline, not a production HA design.

When you finish the lab and no longer need the resources:

```bash
terraform destroy
```

Review the destroy plan and ensure you do not need any data before confirming. `skip_final_snapshot = true` is set for this disposable dev environment.

## Next phases

1. Verify Terraform plan/apply and SSM access.
2. Connect Django to RDS and run migrations; seed the three doctors.
3. Add Docker and Docker Compose for local reproducibility.
4. Add ECR and deploy a container to AWS.
5. Add Kubernetes locally with Minikube (then evaluate EKS only if needed).
6. Add Prometheus/Grafana dashboards, logs, and alerts.
7. Add GitHub Actions CI/CD, image scanning, and deployment automation.
8. Harden secrets, IAM, backups, TLS, audit logging, and recovery.

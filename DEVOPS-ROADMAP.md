# Al-Hadi Hospital - DevOps learning project roadmap

This project will be built incrementally. Complete and verify each stage before moving to the next.

| Stage | Outcome | Evidence/artifact |
|---|---|---|
| 0. Baseline | Understand the Django app, routes, models, and environment config | Architecture notes and working app |
| 1. AWS + Terraform | VPC, EC2, private RDS MySQL, security groups, SSM | `terraform plan`, `apply`, outputs, SSM session |
| 2. Database integration | Django connects to RDS; migrations and seed command work | Successful migration and doctor records |
| 3. Docker | Reproducible Django image and Compose stack | `docker build`, `docker compose up`, health check |
| 4. Image registry | Push versioned image to Amazon ECR | ECR image URI and scan results |
| 5. Kubernetes | Deploy app to Minikube; Deployments, Services, ConfigMaps, Secrets, probes | `kubectl get all`, rollout and rollback |
| 6. Observability | Prometheus metrics and Grafana dashboards; logs and alert rules | Dashboard screenshots and test alert |
| 7. CI/CD | GitHub Actions: lint/test, build, scan, push, deploy | Successful workflow run and rollback procedure |
| 8. Operations/security | Backups, least privilege, TLS, secret rotation, audit and restore drill | Runbooks and evidence |

## Working rules

- This is a learning/portfolio environment, not a live clinical system.
- Use synthetic patient data only. Do not put real patient information in Git, test fixtures, screenshots, logs, or public demos.
- Never commit `.env`, AWS credentials, Terraform state/plans, or database passwords.
- Prefer AWS IAM Identity Center/SSO and short-lived credentials over long-lived access keys.
- Keep the AWS region as `ap-south-1` unless there is a reason to change it.
- Record what you personally configured, tested, and troubleshot. Do not claim production implementation until it has actually been completed and verified.

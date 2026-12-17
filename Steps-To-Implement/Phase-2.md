Fantastic! Your local Django application is working correctly. The system check, migrations, doctor seeding, website and admin page have all passed.

Local Django testing complete

Now we will prepare the project for deployment on AWS EC2.

**One important distinction:** Your local Django tests currently use SQLite by default. They do not yet prove that Django itself can connect to AWS RDS. We will verify that after deploying the application to EC2.

# **Phase 2 — Step 1: Push your project to private GitHub**

Our deployment workflow will be:

**Your Windows machine**

Django source code

**Private GitHub repository**

Version control

**AWS EC2**

Application deployment

**AWS RDS MySQL**

## **Step 1. Check Git installation**

Open PowerShell in your Django project folder:

```
cd "D:\DevOps Project\Al-Hadi-Hospital-Django-Terraform-DevOps-Starter\al_hadi_django_project"
```

Run:

```
git --version
```

If Git is installed, it will display its version.

## **Step 2. Prepare Git security**

Your project already has a `.gitignore` file that excludes important sensitive files:

- `.env`
- `.venv`
- `db.sqlite3`
- Terraform state files
- Terraform plans

One small improvement: Terraform's `.terraform.lock.hcl` should be committed to GitHub so that provider versions remain reproducible.

Open:

```
notepad .\terraform\.gitignore
```

Remove this line if present:

```
.terraform.lock.hcl
```

Save the file.

Do not remove the rules excluding Terraform state, plans or `.tfvars` files.

## **Step 3. Create a private GitHub repository**

Open [GitHub — Create new repository](https://github.com/new?utm_source=chatgpt.com).

Use these details:

| Setting         | Value                     |
| --------------- | ------------------------- |
| Repository name | `al-hadi-hospital-devops` |
| Visibility      | Private                   |
| Add README      | No                        |
| Add .gitignore  | No                        |
| License         | No                        |

Click **Create repository**.

Keep the repository private because this is a hospital management application.

## **Step 4. Initialize Git locally**

Run:

```
git init
```

Set your Git identity if you haven't already configured it:

```
git config --global user.name "Your Name"
git config --global user.email "your-github-email@example.com"
```

Then:

```
git branch -M main
git add .
```

## **Step 5. Verify files before committing**

Run:

```
git status --short
```

Then:

```
git diff --cached --name-only
```

Security checkpoint

Make sure these files are NOT listed:

```
.env
db.sqlite3
terraform/terraform.tfstate
terraform/terraform.tfstate.backup
terraform/tfplan
.venv/
```

Also check that no AWS access keys, passwords or private credentials have been added to source files.

**Do not commit or push yet.** I want to verify your staged file list first.

## **Your next task**

**GitHub preparation**\
**Git installation**

Git installed

Git not installed

**GitHub repository**

Private repository created

Not created yet

**Git staging**

Files staged and reviewed

Encountered an error

Not done yet

Submit results

Once this is verified, we'll commit and push your code, clone it on EC2 using SSM, configure the RDS environment variables, and run Django migrations against your actual AWS MySQL database.

# Al-Hadi Hospital Management System — Django + AWS RDS MySQL

This package converts the supplied HTML/CSS/JavaScript website into a Django application while retaining the supplied frontend styles and image assets. The forms now post to Django and persist records in the configured database.

## Implemented
- Existing public pages and visual assets retained (home, about, doctors, gallery, blog, contact, appointment, privacy, terms).
- Django authentication for patient account registration and sign-in. Staff-only dashboard.
- Database models for doctors, patients, appointments, medical records, user roles and contact messages.
- Appointment requests, contact messages, patient listing, doctor listing, appointment listing, medical-record listing and monthly appointment summary.
- Django Admin for authorized administrators to manage records and appointment statuses.
- Seed command for the three supplied doctors.
- MySQL connection through AWS RDS environment variables. SQLite is available for local smoke testing.

## Important before production
This is an application code package, not a live AWS deployment. No AWS account credentials or RDS endpoint were provided, so no cloud resources have been created and no live database connection has been tested. Do not put AWS keys or database passwords in source control. Configure them as environment variables / AWS Secrets Manager values.

The supplied site contained placeholder/marketing copy (including claims about services, bed counts, emergency coverage, phone/email and testimonials). Review and correct all clinical, operational and contact claims before publishing. The prior template images are generic and have not been verified as photos of the named doctors. No doctor qualifications or specialties were provided; the seeded entries use “Consultant” only.

This starter is not yet a certified electronic medical record system. Before entering real patient/clinical data, arrange a security and privacy review, least-privilege access, encryption, backups and restore testing, audit logging, retention policy, consent workflows and applicable Indian healthcare/data-protection compliance. Medical records are restricted to staff at this stage; more granular doctor/patient permissions should be implemented before real use.

## 1. Create AWS RDS MySQL
1. In AWS Console, create an Amazon RDS for MySQL instance (private access, not publicly accessible).
2. Create a dedicated database, e.g. `al_hadi_hospital`, and a least-privilege DB user.
3. Set the RDS security group inbound rule for TCP 3306 from the application server's security group only. Never allow `0.0.0.0/0`.
4. Enable automated backups, encryption at rest, and deletion protection for production. Keep the endpoint, DB name, username and password securely.
5. For private RDS, deploy the application into the same VPC or a connected network.

## 2. Deploy application on AWS EC2 (recommended starter path)
1. Launch a supported Ubuntu EC2 instance in the same VPC as RDS. Allow inbound HTTPS (443) and SSH only from your admin IP. Do not expose port 8000 publicly.
2. Copy this project to EC2, install Python 3.12, create a virtual environment and install requirements:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```
3. Create `.env` from `.env.example` and set `DJANGO_SECRET_KEY`, `DJANGO_ALLOWED_HOSTS`, `DB_ENGINE=mysql`, `MYSQL_DATABASE`, `MYSQL_USER`, `MYSQL_PASSWORD`, `MYSQL_HOST` (RDS endpoint) and `MYSQL_PORT=3306`. Load these variables through your service manager or AWS Secrets Manager; do not commit `.env`.
4. Run database setup:
   ```bash
   python manage.py check --deploy
   python manage.py migrate
   python manage.py seed_doctors
   python manage.py createsuperuser
   python manage.py collectstatic --noinput
   ```
5. Run behind Gunicorn and an HTTPS reverse proxy (Nginx + ACM-backed load balancer, or another managed TLS setup). Configure process supervision and logs.
6. Test registration, login, appointment creation, admin management, backups and restore before production.

## 3. Local smoke test (optional)
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_doctors
python manage.py createsuperuser
python manage.py runserver
```
Open `http://127.0.0.1:8000/`. Local default uses SQLite. To test MySQL locally, set the same `DB_ENGINE=mysql` and MySQL environment variables.

## Main routes
- `/` or `/index.html` — public home
- `/doctors.html` — doctors from database
- `/appointment.html` — appointment request form
- `/registration.html` and `/login.html` — account access
- `/dashboard/` — staff dashboard
- `/admin/` — Django administration

## Notes
- Create a Django superuser, then use Django Admin to add/disable doctors and manage appointments. The seed command adds the three named doctors.
- The doctor image paths use the original template photos as placeholders. Replace them with approved, correctly identified doctor portraits.
- Contact details were not verified; the old demo phone/email were removed from the footer script. Add confirmed contact information before launch.


## DevOps implementation

See [DEVOPS-ROADMAP.md](DEVOPS-ROADMAP.md) for the staged portfolio plan and [terraform/README.md](terraform/README.md) for AWS setup. Start with the Terraform dev infrastructure; do not deploy real patient data.

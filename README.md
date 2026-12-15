# Clinical Management API

**Patient and medical-record management through a Django REST API**

The Clinical Management API provides account registration, token login, patient management, medical records, and interactive API documentation.

[![Python](https://img.shields.io/badge/Python-3.12%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Django](https://img.shields.io/badge/Backend-Django%206.0.2-092E20?logo=django&logoColor=white)](https://www.djangoproject.com/)
[![Django REST Framework](https://img.shields.io/badge/API-Django%20REST%20Framework-A30000)](https://www.django-rest-framework.org/)
[![SQLite](https://img.shields.io/badge/Database-SQLite-003B57?logo=sqlite&logoColor=white)](https://www.sqlite.org/)

---

## Overview

This backend exposes REST endpoints for account registration and login, patient records, and medical records. Patient and medical-record operations require token authentication and are restricted to data owned by the authenticated account. Swagger UI, ReDoc, and an OpenAPI schema are included for exploring the API.

### Implemented capabilities

- User registration and token login
- Registration validates passwords using Django's configured password validators.
- Patient create, read, update, and delete operations, scoped to the authenticated owner
- Medical-record create, read, update, and delete operations
- Medical records can only reference a patient owned by the authenticated account.
- Patients with medical records cannot be deleted.
- OpenAPI 3 schema with Swagger UI and ReDoc
- SQLite database for local development

### Current boundaries

- Patient and medical-record endpoints require authentication and are scoped to the authenticated account.
- SQLite is the configured database; production deployments need persistent storage and backups.
- Ownership currently uses individual user accounts; clinic, organization, role, and consent policies are not implemented.
- Development settings are not production-ready. Set `DJANGO_SECRET_KEY`, `DJANGO_DEBUG=False`, and `DJANGO_ALLOWED_HOSTS` before deployment.

## Remaining before production launch

- [ ] Review the account-level ownership model against the intended clinic, organization, role, and consent policies.
- [ ] Configure production secrets, `DJANGO_DEBUG=False`, and deployment-specific `DJANGO_ALLOWED_HOSTS`.
- [ ] Select and configure a production database with persistent storage and tested backups.
- [ ] Apply migrations and verify the deployment and recovery process.
- [ ] Configure HTTPS, monitoring, and application log retention.

## Product flow

1. Register an account.
2. Log in to receive an authentication token.
3. Send the token when creating or managing patients and medical records.
4. Each account sees only patients and records that it owns.
5. Explore endpoint schemas and requests in Swagger UI or ReDoc.

## Technology

| Area | Technology |
| --- | --- |
| Runtime | Python 3.12+ |
| Backend | Django 6.0.2 |
| REST API | Django REST Framework 3.16.1 |
| API documentation | drf-spectacular 0.30.0, OpenAPI 3 |
| Authentication | Django REST Framework token authentication |
| Database | SQLite |
| WSGI server | Gunicorn |

## Quick start

Clone the repository and create a virtual environment:

```bash
git clone https://github.com/ar1jml/clinical-backend-system-.git
cd clinical-backend-system-
python -m venv .venv
```

Activate the environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

On macOS or Linux, use:

```bash
source .venv/bin/activate
```

Install dependencies, apply migrations, and start the development server:

```bash
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

The API will be available at `http://127.0.0.1:8000/`.

### Production configuration

The application reads production settings from environment variables:

| Variable | Purpose |
| --- | --- |
| `DJANGO_SECRET_KEY` | Private Django signing key. Always set a unique, securely generated value in production. |
| `DJANGO_DEBUG` | Set to `False` in production. |
| `DJANGO_ALLOWED_HOSTS` | Comma-separated hostnames served by this deployment. |

These settings do not configure a production database; the project currently uses SQLite. Configure persistent storage and backups before deployment.

### Production server

For Linux-based deployments, configure production settings, apply migrations, then start with Gunicorn:

```bash
gunicorn config.wsgi:application --bind 0.0.0.0:8000
```

Gunicorn does not support Windows. Use `python manage.py runserver` for local development on Windows.

## Documentation

Project documentation:

- [Product Requirements Document](./PRD.md) - Scope, capabilities, and production readiness.
- [Implementation Guide](./Implementation_Guide.md) - Setup, endpoint usage, checks, and deployment.
- [Technical Architecture](./Technical_Architecture.md) - Components, data model, routes, and access rules.

Start the server to open the interactive API references:

- Swagger UI: `http://127.0.0.1:8000/api/docs/`
- ReDoc: `http://127.0.0.1:8000/api/redoc/`
- OpenAPI schema: `http://127.0.0.1:8000/api/schema/`

### API endpoints

| Method | Endpoint | Access |
| --- | --- | --- |
| `POST` | `/api/accounts/register/` | Public |
| `POST` | `/api/accounts/login/` | Public |
| `GET`, `POST` | `/api/patients/patients/` | Token required |
| `GET`, `PUT`, `PATCH`, `DELETE` | `/api/patients/patients/{id}/` | Token required |
| `GET`, `POST` | `/api/records/records/` | Token required |
| `GET`, `PUT`, `PATCH`, `DELETE` | `/api/records/records/{id}/` | Token required |

### Authentication

Log in with a username and password to receive a token:

```http
POST /api/accounts/login/
Content-Type: application/json

{
  "username": "your-username",
  "password": "your-password"
}
```

Send the returned token to patient and medical-record endpoints:

```http
Authorization: Token YOUR_TOKEN_HERE
```

### Create a medical record

```http
POST /api/records/records/
Content-Type: application/json
Authorization: Token YOUR_TOKEN_HERE

{
  "patient": 1,
  "diagnosis": "Example diagnosis",
  "treatment": "Example treatment",
  "notes": "Optional notes"
}
```

## License

This repository does not currently include a `LICENSE` file, so usage terms have not been specified.

---

Built by Arafat J. | Python Backend Developer

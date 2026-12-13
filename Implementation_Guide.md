# Implementation Guide

## Prerequisites

- Python 3.12 or newer.
- Git.
- A terminal. PowerShell examples are provided for Windows.

The repository pins its Python dependencies in [`requirements.txt`](./requirements.txt). The default database is SQLite.

## Local setup

Clone the repository and create a virtual environment:

```powershell
git clone https://github.com/ar1jml/clinical-backend-system-.git
cd clinical-backend-system-
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install dependencies, apply migrations, and start Django:

```powershell
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

On macOS or Linux, activate the environment with:

```bash
source .venv/bin/activate
```

The development server listens at `http://127.0.0.1:8000/`.

## API documentation

With the development server running:

- Swagger UI: `http://127.0.0.1:8000/api/docs/`
- ReDoc: `http://127.0.0.1:8000/api/redoc/`
- OpenAPI schema: `http://127.0.0.1:8000/api/schema/`

The schema can also be validated from the command line:

```powershell
python manage.py spectacular --validate
```

## Endpoints

| Method | Endpoint | Authentication |
| --- | --- | --- |
| `POST` | `/api/accounts/register/` | Public |
| `POST` | `/api/accounts/login/` | Public |
| `GET`, `POST` | `/api/patients/patients/` | Public |
| `GET`, `PUT`, `PATCH`, `DELETE` | `/api/patients/patients/{id}/` | Public |
| `GET`, `POST` | `/api/records/records/` | Token required |
| `GET`, `PUT`, `PATCH`, `DELETE` | `/api/records/records/{id}/` | Token required |

Patient routes are currently public. Medical-record routes require a token, but the current querysets are not scoped to the logged-in user. Review the access policy before using real patient data.

## Response codes

| Status | When it is returned |
| --- | --- |
| `200 OK` | Successful list or retrieve requests, successful `PUT` or `PATCH` updates, and successful login. |
| `201 Created` | Successful account registration or resource creation. |
| `204 No Content` | Successful resource deletion. |
| `400 Bad Request` | Request data fails serializer validation, or login credentials are missing or invalid. |
| `401 Unauthorized` | A medical-record request has no token or an invalid token. Send a valid token in the `Authorization: Token YOUR_TOKEN_HERE` header. |
| `404 Not Found` | A detail request targets a patient or medical record that does not exist. |

These are the current Django REST Framework responses for the routes above. Patient routes are public, so they do not require a token; medical-record routes use token authentication.

## Request examples

### Register

```http
POST /api/accounts/register/
Content-Type: application/json

{
  "username": "doctor1",
  "email": "doctor1@example.com",
  "password": "replace-with-a-strong-password"
}
```

### Log in

```http
POST /api/accounts/login/
Content-Type: application/json

{
  "username": "doctor1",
  "password": "replace-with-a-strong-password"
}
```

The response contains a token. Include it when calling medical-record endpoints:

```http
Authorization: Token YOUR_TOKEN_HERE
```

### Create a patient

```http
POST /api/patients/patients/
Content-Type: application/json

{
  "first_name": "Amina",
  "last_name": "Example",
  "date_of_birth": "1998-02-10",
  "phone": "555-0100",
  "address": "Example address"
}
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

## Checks and tests

Run Django's configuration checks:

```powershell
python manage.py check
```

Run the test discovery command:

```powershell
python manage.py test
```

The current app test modules contain no test cases yet, so the test command reports that no tests were run. Add tests for permissions and CRUD behavior before production use.

## Production deployment

The included settings are for local development. Before deployment:

1. Load a private `SECRET_KEY` from a deployment-managed secret.
2. Set `DEBUG = False` and configure `ALLOWED_HOSTS`.
3. Define production authentication and authorization rules.
4. Configure a production database, persistent storage, migrations, backups, and monitoring.
5. Serve traffic over HTTPS.

Gunicorn is included for Linux-based deployments:

```bash
gunicorn config.wsgi:application --bind 0.0.0.0:8000
```

Gunicorn does not support Windows. Use Django's development server only for local development.

## Troubleshooting

- **`ModuleNotFoundError` for a project dependency:** activate the virtual environment and run `python -m pip install -r requirements.txt`.
- **Database tables are missing:** run `python manage.py migrate`.
- **Medical-record request returns `401 Unauthorized`:** include a valid token using the `Authorization: Token ...` header.
- **Swagger UI or ReDoc is unavailable:** confirm the server is running and open the exact documentation URLs listed above.

## Configuration notes

The project currently reads configuration directly from `config/settings.py`; it does not load a `.env` file. Do not commit deployment secrets. If environment-based settings are introduced, document the supported variable names and defaults alongside that implementation.

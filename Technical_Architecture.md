# Technical Architecture

## Overview

The system is a Django monolith exposing REST endpoints through Django REST Framework. Its three application modules are `accounts`, `patients`, and `records`. SQLite is the configured database. `drf-spectacular` generates the OpenAPI schema and serves Swagger UI and ReDoc.

## Components

| Component | Responsibility |
| --- | --- |
| `config` | Django settings, root URL routing, and WSGI entry point. |
| `accounts` | User registration and token login endpoints. |
| `patients` | Patient model, serializer, and CRUD viewset. |
| `records` | Medical-record model, serializer, and CRUD viewset. |
| Django REST Framework | Request parsing, serializers, viewsets, token authentication, and routing. |
| drf-spectacular | OpenAPI schema generation and documentation views. |
| SQLite | Local relational persistence configured in `config/settings.py`. |

## Request flow

1. A client sends an HTTP request to the Django URL resolver.
2. `config/urls.py` routes it to the relevant app URL configuration or documentation view.
3. Account views or a DRF model viewset handle the request.
4. Serializers validate incoming data and convert model instances to response data.
5. Django ORM reads or writes the configured database.
6. DRF returns a JSON response.

## Routes

Root URL configuration mounts app routes under `/api/`. Each router also registers a resource name, so current resource paths include the repeated segment:

- Accounts: `/api/accounts/register/`, `/api/accounts/login/`
- Patients: `/api/patients/patients/` and `/api/patients/patients/{id}/`
- Records: `/api/records/records/` and `/api/records/records/{id}/`
- OpenAPI schema: `/api/schema/`
- Swagger UI: `/api/docs/`
- ReDoc: `/api/redoc/`

## Data model

### User

Accounts use Django's built-in `auth.User` model. Registration accepts `username`, `email`, and `password`; the serializer creates the account with `User.objects.create_user`, which applies Django's password hashing.

### Patient

The `Patient` model contains:

- `first_name` and `last_name` (up to 100 characters each)
- `date_of_birth`
- `phone` (up to 20 characters)
- `address`
- `created_at` (set when the row is created)

### MedicalRecord

The `MedicalRecord` model contains:

- `patient`, a foreign key to `Patient`
- `diagnosis`
- `treatment`
- `notes` (optional)
- `created_at` (set when the row is created)

Deleting a patient cascades to its medical records. The current model does not attach records or patients to a user or organization.

## Authentication and permissions

DRF uses token authentication by default and requires authenticated access unless a view overrides the default permission:

- Registration explicitly allows unauthenticated requests.
- Patient viewsets require authentication and filter by patient owner.
- Medical-record viewsets require authentication and filter through the owning patient.
- The login endpoint returns a token after valid credentials are submitted.

Medical-record querysets currently return all records to any authenticated user. Authentication alone does not provide per-user data isolation. This is a production security boundary that requires a product decision and implementation.

## API schema

`REST_FRAMEWORK["DEFAULT_SCHEMA_CLASS"]` uses `drf_spectacular.openapi.AutoSchema`. Project metadata is defined by `SPECTACULAR_SETTINGS`. Schema and UI views are registered in the root URL configuration.

## Deployment

The default settings use SQLite, `DEBUG = True`, an empty `ALLOWED_HOSTS`, and a development secret in the settings module. These defaults are for local development only. A deployment needs protected secret management, production settings, an appropriate database and backup plan, HTTPS, and monitoring. Gunicorn is included for Linux-based WSGI deployments; it is not supported on Windows.

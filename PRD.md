# Product Requirements Document

## Summary

Clinical Management API is a Django REST Framework backend for account registration, patient records, and medical records. It provides token login and OpenAPI documentation. This document distinguishes the current implementation from requirements that remain before production use.

## Problem and goals

The service provides a central HTTP API for managing patient details and clinical records. Its goals are to:

- Accept account registration and issue an authentication token at login.
- Provide create, read, update, and delete operations for patients and medical records.
- Associate each medical record with a patient.
- Publish an OpenAPI schema with Swagger UI and ReDoc.

## Users

- API clients integrating patient and medical-record workflows.
- Developers running and maintaining the backend.

The current code does not define clinical roles, organization boundaries, or patient ownership.

## Scope

### Implemented capabilities

| Capability | Current behavior |
| --- | --- |
| Account registration | Creates a Django user from username, email, and password. |
| Login | Returns a token through Django REST Framework's token-auth endpoint. |
| Patient management | Provides list, detail, create, update, and delete operations. |
| Medical-record management | Provides list, detail, create, update, and delete operations. |
| Record-to-patient association | Each record references one patient; deleting a patient also deletes related records. |
| API documentation | Serves an OpenAPI schema, Swagger UI, and ReDoc. |

### Not currently implemented

- Role-based access or organization-level separation.
- Patient ownership, consent, or per-user data filtering.
- Appointment scheduling, billing, or a frontend application.
- Password reset, email verification, or audit history.
- Production database configuration, monitoring, and backup automation.

## Current access rules

- Registration and patient endpoints allow unauthenticated requests.
- Medical-record endpoints require token authentication.
- Authenticated users can access the complete medical-record queryset; records are not filtered by user.
- The API documentation endpoints can be opened without an API token.

These are descriptions of current behavior, not recommendations for production access policy.

## Requirements and acceptance criteria

1. A client can submit a valid registration request and receive the created account data.
2. A client can submit valid credentials to the login endpoint and receive an authentication token.
3. Patient collection and detail endpoints support the standard CRUD operations.
4. Medical-record collection and detail endpoints support the standard CRUD operations for authenticated requests.
5. A medical record must reference an existing patient.
6. The OpenAPI schema is available at `/api/schema/`; Swagger UI and ReDoc are available at `/api/docs/` and `/api/redoc/`.
7. Production deployment must define and verify the intended authentication and authorization policy before storing real clinical data.

## Production readiness

Before using this service with real patient information:

- Require authentication and define appropriate authorization for patient and record data.
- Decide whether records should be scoped by user, clinic, or another ownership model.
- Replace development settings, including the secret key, debug mode, and allowed hosts.
- Select a production database and establish tested backup and recovery procedures.
- Define retention, audit, privacy, and incident-response requirements for the applicable jurisdiction.
- Add automated tests for account, permission, patient, and medical-record behavior.
- Configure HTTPS, monitoring, and operational log retention.

## Out of scope

This document does not define medical workflows, clinical decision support, regulatory certification, or a user interface. Those requirements need product and domain-owner input.

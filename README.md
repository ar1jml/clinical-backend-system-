# Clinical Management API

### Patient and medical-record management through a Django REST API.

Built with Django REST Framework, this backend provides user registration, token login, patient management, medical records, and interactive API documentation.

![Python](https://img.shields.io/badge/Python-Backend-3776AB?logo=python&logoColor=white)
![Django REST Framework](https://img.shields.io/badge/API-Django%20REST-092E20?logo=django&logoColor=white)
![SQLite](https://img.shields.io/badge/Database-SQLite-003B57?logo=sqlite&logoColor=white)

## Overview

The Clinical Management API is a backend service for managing patients and their medical records. It exposes REST endpoints, uses token authentication for protected operations, and publishes an OpenAPI schema for exploring the API.

## Features

- User Registration
- User Login
- Token Authentication
- Patient CRUD (Create, Read, Update, Delete)
- Medical Records CRUD
- OpenAPI schema with Swagger UI and ReDoc

## Documentation

Start the development server to access the interactive API references:

- Swagger UI: `http://127.0.0.1:8000/api/docs/`
- ReDoc: `http://127.0.0.1:8000/api/redoc/`
- OpenAPI schema: `http://127.0.0.1:8000/api/schema/`

## Tech Stack

- Python
- Django
- Django REST Framework
- SQLite

## Installation

### 1. Clone Repository

```bash
git clone https://github.com/ar1jml/clinical-backend-system-.git
cd clinical-backend-system-
```

### 2. Create and Activate a Virtual Environment

PowerShell:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

macOS/Linux:

```bash
python -m venv venv
source venv/bin/activate
```

 3️⃣ Install Dependencies

pip install -r requirements.txt

 4️⃣ Apply Migrations

python manage.py migrate

 5️⃣ Run Server

python manage.py runserver

Server runs at:
http://127.0.0.1:8000/

---

Production Deployment

Gunicorn is included as the WSGI server for Linux-based deployments. Before deploying, configure Django with a private `SECRET_KEY`, set `DEBUG = False`, and define `ALLOWED_HOSTS` for your deployment domain. The current project settings are for local development and are not production-ready.

After configuring production settings and applying migrations, start the application with:

```bash
gunicorn config.wsgi:application --bind 0.0.0.0:8000
```

Gunicorn does not support Windows; use `python manage.py runserver` for local development on Windows. This project uses SQLite, so configure persistent storage and backups if deploying it.

---

## Authentication

Medical-record endpoints require token authentication. Registration and patient endpoints are currently accessible without a token. Log in to receive a token, then send it to protected endpoints in the `Authorization` header:

1. Register a user.
2. Log in to receive a token.
3. Use the token on protected endpoints.

```http
Authorization: Token YOUR_TOKEN_HERE
```

---

## API Examples

---

Register

POST  
http://127.0.0.1:8000/api/accounts/register/

Body → Raw → JSON

{
  "username": "doctor1",
  "email": "doctor1@test.com",
  "password": "123456"
}

Expected Response:

{
  "id": 1,
  "username": "doctor1",
  "email": "doctor1@test.com"
}

---
 2️⃣ Login

POST  
http://127.0.0.1:8000/api/accounts/login/

Body:

{
  "username": "doctor1",
  "password": "123456"
}

Expected Response:

{
  "token": "your_generated_token_here"
}

Copy the token.

---

3️⃣ Create Patient

POST  
http://127.0.0.1:8000/api/patients/patients/

Headers:

Authorization: Token YOUR_TOKEN_HERE

Body:

{
  "first_name": "Ahmed",
  "last_name": "Ali",
  "date_of_birth": "1998-02-10",
  "phone": "0912345678",
  "address": "Addis Ababa"
}

Expected Response:

{
  "id": 1,
  "first_name": "Ahmed",
  "last_name": "Ali"
}

---

 4️⃣ Create Medical Record

POST  
http://127.0.0.1:8000/api/records/records/

Headers:

Authorization: Token YOUR_TOKEN_HERE

Body:

{
  "patient": 1,
  "diagnosis": "Flu",
  "treatment": "Rest + Paracetamol",
  "notes": "Mild fever"
}

Expected Response:

{
  "id": 1,
  "patient": 1,
  "diagnosis": "Flu"
}

---

 5️⃣ Get Patients

GET  
http://127.0.0.1:8000/api/patients/patients/

(Add token in headers)

---

 6️⃣ Get Records

GET  
http://127.0.0.1:8000/api/records/records/

(Add token in headers)

---
7️⃣ Update Patient

PUT  
http://127.0.0.1:8000/api/patients/patients/1/

(Add token in headers)

---
 8️⃣ Delete Patient

DELETE  
http://127.0.0.1:8000/api/patients/patients/1/

(Add token in headers)

---

## License

No license file is currently included in this repository.

---

Built by Arafat J. | Python Backend Developer

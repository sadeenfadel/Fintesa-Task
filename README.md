# Fintesa-Task


# User Authentication and Authorization System

## Project Overview

**Description:**  
A Django REST Framework-based API for user authentication and authorization.  
Users can register, log in, and access protected resources using JWT tokens.  
The system includes role-based access control with basic roles (user, admin) and permissions.

**Technologies:**  
- Python 3.12  
- Django 5.2  
- Django REST Framework  
- PostgreSQL  
- Simple JWT (for token authentication)  
- SQLite (default, can use any database)

---

---

## Data Models

### User
- `username`: string  
- `email`: string (unique)  
- `password`: hashed  
- `role`: ForeignKey to Role  

### Role
- `name`: string (`user` or `admin`)  
- `permissions`: ManyToManyField to Permission  

### Permission
- `name`: string

---

## API Endpoints

| Method | Endpoint               | Description                          | Auth Required | Role |
|--------|-----------------------|--------------------------------------|---------------|------|
| POST   | `/api/register/`       | Register a new user                   | No            | Any  |
| POST   | `/api/login/`          | Login user and return JWT             | No            | Any  |
| GET    | `/api/profile/`        | Get current authenticated user        | Yes           | Any  |
| GET    | `/api/admin-dashboard/`| Admin-only endpoint                   | Yes           | Admin|
| POST   | `/api/logout/`         | Logout by blacklisting refresh token | Yes           | Any  |
| POST   | `/api/token/`          | Obtain JWT token                      | No            | Any  |
| POST   | `/api/token/refresh/`  | Refresh JWT token                     | Yes           | Any  |

---

## Authentication

- JWT is used for authentication.  
- Protected endpoints require `Authorization: Bearer <access_token>` header.  
- Admin-only endpoints require user role = `admin`.

---

## Setup Instructions

1. **Clone the repository**
```bash
git clone https://github.com/sadeenfadel/Fintesa-Task.git
cd Fintesa-Task

```

2. **Install dependencies using pipenv**
 - pipenv install --dev
 - pipenv install psycopg2-binary
 - pipenv shell

 3. **onfigure Database in settings.py:**
  - DATABASES = {
       'default': {
          'ENGINE': 'django.db.backends.postgresql',
          'NAME': '<your_db_name>',
          'USER': '<your_db_user>',
          'PASSWORD': '<your_db_password>',
          'HOST': 'localhost',
          'PORT': '5432',
    }
}

 4. **Run migrations**
  - python manage.py makemigrations
  - python manage.py migrate

 5. **Run the server**
   - python manage.py runserver



**NOTES**

-Include Bearer before the access token in the Authorization header.

-Access tokens expire in 5 minutes; use refresh token to generate a new one.

-Use any REST client (Postman, curl, HTTPie, or DRF Browsable API with Authorize button) to test the API.

-Roles and permissions can be extended as needed.

-After clone, run pipenv install --dev and pipenv shell to set up the environment.

-Make sure PostgreSQL is installed and running before migrations.
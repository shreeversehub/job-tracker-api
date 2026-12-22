# 📋 Job Application Tracker API

A CRUD REST API to track job and internship applications, built with Django REST Framework and SQLite.

## ✨ Features
- Create, view, update and delete applications
- Filter by status and search by company or role
- Pagination and date validation
- API tests

## 🔄 Workflow
Request → Router → ViewSet → Serializer (validation) → Model → SQLite

## 🗂️ Project Structure
```
job-tracker-api/
├── applications/   # model, serializer, views, tests
├── config/         # settings and URLs
├── manage.py
└── requirements.txt
```

## 🚀 Run Locally
```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```
Open http://127.0.0.1:8000/api/applications/

## 🔗 Endpoints
| Method | URL | Action |
|---|---|---|
| GET | /api/applications/ | List |
| POST | /api/applications/ | Create |
| GET | /api/applications/{id}/ | Retrieve |
| PUT / PATCH | /api/applications/{id}/ | Update |
| DELETE | /api/applications/{id}/ | Delete |

Query options: `?status=interview`, `?search=acme`, `?page=2`

Status values: `applied`, `interview`, `offer`, `rejected`

## 🧪 Tests
```bash
python manage.py test
```

## ⚠️ Note
There is no authentication, so run it locally only.

## 🎓 Concepts Covered
Models and migrations, serializers, ViewSets, routers, validation and API testing.

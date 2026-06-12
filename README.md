# TaskManager API

A simple task manager REST API I built with Django and DRF. Has JWT login and different roles for users and admins. Also has a basic HTML frontend so you can try it out without Postman.

## Project structure

```
taskmanager/
├── accounts/          # user model, register, login, profile
├── tasks/             # task model, CRUD, permissions
├── templates/         # HTML pages (index + dashboard)
├── static/css/        # stylesheet
├── taskmanager/       # settings, urls
├── manage.py
├── requirements.txt
└── README.md
```

## Getting started

1. Create a virtual environment
```bash
python -m venv venv
source venv/bin/activate
```

2. Install dependencies
```bash
pip install -r requirements.txt
```

3. Run migrations
```bash
python manage.py makemigrations accounts tasks
python manage.py migrate
```

4. (optional) Create a superuser
```bash
python manage.py createsuperuser
```

5. Start the server
```bash
python manage.py runserver
```

Then go to http://127.0.0.1:8000

## Pages

| URL            | What it is                    |
|----------------|-------------------------------|
| `/`            | Login / Register page         |
| `/dashboard/`  | Task dashboard (need JWT)     |
| `/docs/`       | Swagger UI                    |
| `/redoc/`      | ReDoc                         |
| `/admin/`      | Django admin                  |

## API

All endpoints are under `/api/v1/`.

### Auth

| Method | URL                          | Auth | Description         |
|--------|------------------------------|------|---------------------|
| POST   | `/api/v1/auth/register/`     | No   | Create account      |
| POST   | `/api/v1/auth/login/`        | No   | Login, get tokens   |
| GET    | `/api/v1/auth/me/`           | Yes  | Your profile        |
| POST   | `/api/v1/auth/token/refresh/`| No   | Refresh token       |

### Tasks

| Method | URL                     | Auth     | Description                |
|--------|-------------------------|----------|----------------------------|
| GET    | `/api/v1/tasks/`        | Yes      | List your tasks            |
| POST   | `/api/v1/tasks/`        | Yes      | Create a task              |
| GET    | `/api/v1/tasks/<id>/`   | Yes      | Get one task               |
| PUT    | `/api/v1/tasks/<id>/`   | Yes      | Update task (full)         |
| PATCH  | `/api/v1/tasks/<id>/`   | Yes      | Update task (partial)      |
| DELETE | `/api/v1/tasks/<id>/`   | Yes      | Delete task                |
| GET    | `/api/v1/admin/tasks/`  | Admin    | See all tasks              |

You can filter tasks:
```
GET /api/v1/tasks/?status=todo
GET /api/v1/tasks/?priority=high
```

## Testing with curl

Register:
```bash
curl -X POST http://127.0.0.1:8000/api/v1/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{"username":"alice","email":"test@test.com","password":"Str0ng!Pass","password2":"Str0ng!Pass"}'
```

Login:
```bash
curl -X POST http://127.0.0.1:8000/api/v1/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{"email":"test@test.com","password":"Str0ng!Pass"}'
```

Create a task (use the access token from login):
```bash
curl -X POST http://127.0.0.1:8000/api/v1/tasks/ \
  -H "Authorization: Bearer <your_access_token>" \
  -H "Content-Type: application/json" \
  -d '{"title":"Write unit tests","priority":"high","status":"todo"}'
```

## Permissions

| Action                   | user | admin |
|--------------------------|------|-------|
| Register / Login         | yes  | yes   |
| Create task              | yes  | yes   |
| View own tasks           | yes  | yes   |
| View other users' tasks  | no   | yes   |
| Edit own task            | yes  | yes   |
| Delete own task          | yes  | yes   |
| Edit / delete any task   | no   | yes   |

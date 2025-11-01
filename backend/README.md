# CampusFix Backend (FastAPI)

## Setup

1. Create and activate a Python 3.10+ virtual environment.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Optional: create `.env` in `backend/app` or `backend/` with overrides:

```
SECRET_KEY=change_me
SQL_ALCHEMY_DATABASE_URI=sqlite:///./campusfix.db
ACCESS_TOKEN_EXPIRE_MINUTES=1440
```

## Run

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

API docs: `http://localhost:8000/docs`

## Endpoints overview
- Auth: `/api/auth/signup`, `/api/auth/login` (OAuth2 password flow)
- Users: `/api/users/me`, `/api/users/` (admin), `/api/users/{id}` (admin)
- Issues: CRUD `/api/issues`
- Feedback: `/api/feedback`
- Notifications: `/api/notifications`
- Admin: `/api/admin/analytics`, `/api/admin/assign/{issue_id}/{technician_id}`

## CORS
CORS is enabled for local Expo development. Adjust `cors_allow_origins` in `app/core/config.py` as needed.

## DB
Default is SQLite file `campusfix.db` in `backend/`. Switch via `SQL_ALCHEMY_DATABASE_URI`.



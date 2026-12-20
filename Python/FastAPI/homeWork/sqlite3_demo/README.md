# User CRUD API — SQLite3 Demo

This version implements the user CRUD API with Python's built-in `sqlite3`
module. Backend code and `users.db` are in `backend/`; the browser UI is in
`frontend/`. On first run with an empty database, the API imports sample
records from `Python/FastAPI/users.json`. After that import, SQLite is the
source of truth; API changes are not written back to the JSON file.
User IDs are stored as primary keys, while each full user record is retained
in the database so nested and optional fields round-trip unchanged.

The updated assignment is available as
[FastAPI User Management SQLite Homework.pdf](./FastAPI%20User%20Management%20SQLite%20Homework.pdf),
with an [editable HTML source](./FastAPI%20User%20Management%20SQLite%20Homework.html).

## Start everything

Start from the repository root and open two terminals. In each terminal,
change to `Python/FastAPI` before running the server command so Python can
import the `homeWork` package.

1. Install dependencies once:

   ```bash
   python3 -m pip install -r Python/FastAPI/requirements.txt
   ```

2. In terminal 1, start the backend:

   ```bash
   cd Python/FastAPI
   python3 -m uvicorn homeWork.sqlite3_demo.backend.user_operation:app --host 127.0.0.1 --port 8001 --reload
   ```

3. In terminal 2, start the frontend:

   ```bash
   cd Python/FastAPI
   python3 -m http.server 5500 --directory homeWork/sqlite3_demo/frontend
   ```

4. Open [the user directory](http://127.0.0.1:5500) to view and add users, or
[Swagger UI](http://127.0.0.1:8001/docs) to try the API directly. Keep both
terminals running; press `Ctrl+C` in each to stop the servers. The backend
allows browser requests from `localhost:5500` and `127.0.0.1:5500`.

## Endpoints

| Method | URL | Behavior |
| --- | --- | --- |
| `GET` | `/users` | Return all users |
| `GET` | `/users/{user_id}` | Return one user |
| `POST` | `/users` | Add a user; assign an ID if omitted |
| `PUT` | `/users/{user_id}` | Replace a user |
| `PATCH` | `/users/{user_id}` | Update the provided user fields |
| `DELETE` | `/users/{user_id}` | Delete and return a user |

The API returns `404` when a requested user does not exist, `409` when a
`POST` request specifies an ID that is already in use, and `422` for a
non-integer ID. Records persist in SQLite across requests and restarts.

The original JSON-backed API remains in `homeWork/user_operation.py`; the
SQLite implementation and user directory are separate.

import json
import sqlite3
from contextlib import closing
from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="User Operations API")
DATABASE_FILE = Path(__file__).resolve().with_name("users.db")
LEGACY_USERS_FILE = Path(__file__).resolve().parents[3] / "users.json"

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:5500", "http://localhost:5500"],
    allow_credentials=False,
    allow_methods=["GET", "POST", "PUT", "PATCH", "DELETE"],
    allow_headers=["Content-Type"],
)


def initialize_database() -> None:
    with closing(sqlite3.connect(DATABASE_FILE)) as connection, connection:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY,
                data TEXT NOT NULL
            )
            """
        )
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS app_metadata (
                key TEXT PRIMARY KEY,
                value TEXT NOT NULL
            )
            """
        )

        imported = connection.execute(
            "SELECT 1 FROM app_metadata WHERE key = ?",
            ("legacy_json_imported",),
        ).fetchone()
        if imported is not None:
            return

        user_count = connection.execute("SELECT COUNT(*) FROM users").fetchone()[0]
        if user_count == 0 and LEGACY_USERS_FILE.exists():
            with LEGACY_USERS_FILE.open(encoding="utf-8") as file:
                users = json.load(file)

            if not isinstance(users, list) or any(
                not isinstance(user, dict) for user in users
            ):
                raise ValueError(
                    f"{LEGACY_USERS_FILE} must contain a JSON array of user objects"
                )
            if any(
                not isinstance(user.get("id"), int)
                or isinstance(user.get("id"), bool)
                for user in users
            ):
                raise ValueError(
                    f"Every user in {LEGACY_USERS_FILE} must have an integer id"
                )

            connection.executemany(
                "INSERT INTO users (id, data) VALUES (?, ?)",
                [(user["id"], json.dumps(user)) for user in users],
            )

        connection.execute(
            "INSERT INTO app_metadata (key, value) VALUES (?, ?)",
            ("legacy_json_imported", "1"),
        )


def find_user(connection: sqlite3.Connection, user_id: int) -> dict[str, Any]:
    row = connection.execute(
        "SELECT data FROM users WHERE id = ?",
        (user_id,),
    ).fetchone()
    if row is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found",
        )
    return json.loads(row[0])


initialize_database()


@app.get("/users")
def get_users() -> list[dict[str, Any]]:
    with closing(sqlite3.connect(DATABASE_FILE)) as connection:
        rows = connection.execute("SELECT data FROM users ORDER BY id").fetchall()
    return [json.loads(row[0]) for row in rows]


@app.get("/users/{user_id}")
def get_user(user_id: int) -> dict[str, Any]:
    with closing(sqlite3.connect(DATABASE_FILE)) as connection:
        return find_user(connection, user_id)


@app.post("/users", status_code=status.HTTP_201_CREATED)
def create_user(payload: dict[str, Any]) -> dict[str, Any]:
    user = payload.copy()

    if "id" in user and (
        not isinstance(user["id"], int) or isinstance(user["id"], bool)
    ):
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="User id must be an integer",
        )

    with closing(sqlite3.connect(DATABASE_FILE)) as connection, connection:
        try:
            if "id" in user:
                connection.execute(
                    "INSERT INTO users (id, data) VALUES (?, ?)",
                    (user["id"], json.dumps(user)),
                )
            else:
                cursor = connection.execute(
                    "INSERT INTO users (data) VALUES (?)",
                    ("{}",),
                )
                user["id"] = cursor.lastrowid
                connection.execute(
                    "UPDATE users SET data = ? WHERE id = ?",
                    (json.dumps(user), user["id"]),
                )
        except sqlite3.IntegrityError:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="User id already exists",
            ) from None

    return user


@app.put("/users/{user_id}")
def replace_user(user_id: int, payload: dict[str, Any]) -> dict[str, Any]:
    replacement = {**payload, "id": user_id}
    with closing(sqlite3.connect(DATABASE_FILE)) as connection, connection:
        cursor = connection.execute(
            "UPDATE users SET data = ? WHERE id = ?",
            (json.dumps(replacement), user_id),
        )
        if cursor.rowcount == 0:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found",
            )
    return replacement


@app.patch("/users/{user_id}")
def update_user(user_id: int, payload: dict[str, Any]) -> dict[str, Any]:
    with closing(sqlite3.connect(DATABASE_FILE)) as connection, connection:
        user = find_user(connection, user_id)
        updated = {**user, **payload, "id": user_id}
        connection.execute(
            "UPDATE users SET data = ? WHERE id = ?",
            (json.dumps(updated), user_id),
        )
    return updated


@app.delete("/users/{user_id}")
def delete_user(user_id: int) -> dict[str, Any]:
    with closing(sqlite3.connect(DATABASE_FILE)) as connection, connection:
        user = find_user(connection, user_id)
        connection.execute("DELETE FROM users WHERE id = ?", (user_id,))
    return user

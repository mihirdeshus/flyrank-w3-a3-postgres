import os

import psycopg
from dotenv import load_dotenv
from psycopg.rows import dict_row

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise RuntimeError("DATABASE_URL is not set")


def get_connection():
    return psycopg.connect(
        DATABASE_URL,
        row_factory=dict_row,
    )


def init_db():
    with get_connection() as db:
        db.execute(
            """
            CREATE TABLE IF NOT EXISTS tasks (
                id SERIAL PRIMARY KEY,
                title TEXT NOT NULL,
                done BOOLEAN NOT NULL DEFAULT FALSE
            )
            """
        )

        count = db.execute(
            "SELECT COUNT(*) AS count FROM tasks"
        ).fetchone()["count"]

        if count == 0:
            with db.cursor() as cursor:
                cursor.executemany(
                    """
                    INSERT INTO tasks (title, done)
                    VALUES (%s, %s)
                    """,
                    [
                        ("Learn FastAPI", False),
                        ("Connect SQLite database", False),
                        ("Test the CRUD API", False),
                    ],
                )

        db.commit()


def get_all_tasks():
    with get_connection() as db:
        return db.execute(
            "SELECT id, title, done FROM tasks ORDER BY id"
        ).fetchall()


def get_task(task_id):
    with get_connection() as db:
        return db.execute(
            "SELECT id, title, done FROM tasks WHERE id = %s",
            (task_id,),
        ).fetchone()


def create_task(title):
    with get_connection() as db:
        row = db.execute(
            """
            INSERT INTO tasks (title, done)
            VALUES (%s, %s)
            RETURNING id, title, done
            """,
            (title, False),
        ).fetchone()

        db.commit()
        return row


def update_task(task_id, title, done):
    with get_connection() as db:
        row = db.execute(
            """
            UPDATE tasks
            SET title = %s, done = %s
            WHERE id = %s
            RETURNING id, title, done
            """,
            (title, done, task_id),
        ).fetchone()

        db.commit()
        return row


def delete_task(task_id):
    with get_connection() as db:
        cursor = db.execute(
            "DELETE FROM tasks WHERE id = %s",
            (task_id,),
        )

        deleted = cursor.rowcount > 0

        db.commit()

        return deleted
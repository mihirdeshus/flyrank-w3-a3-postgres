# FlyRank W3 A2 — CRUD API with SQLite

A simple FastAPI task CRUD API backed by SQLite.

## What this assignment demonstrates

- The same CRUD endpoints as the in-memory API
- SQLite persistence
- Automatic database and table creation
- Three seed tasks on the first run only
- Parameterized SQL queries
- Correct `200`, `201`, `204`, `400`, and `404` responses

## Tech stack

- Python 3.10+
- FastAPI
- SQLite (`sqlite3` from Python's standard library)
- Uvicorn

SQLite was chosen because it is lightweight, requires no separate database server, and stores the database in one file.

## Project structure

```text
.
├── main.py
├── requirements.txt
├── README.md
├── .gitignore
└── tasks.db              # created automatically; not committed
```

## Setup

Create and activate a virtual environment if desired:

```bash
python -m venv .venv
```

Windows:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run

```bash
uvicorn main:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

FastAPI's interactive docs are available at:

```text
http://127.0.0.1:8000/docs
```

## Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/tasks` | Get all tasks |
| GET | `/tasks/{id}` | Get one task |
| POST | `/tasks` | Create a task |
| PUT | `/tasks/{id}` | Update a task |
| DELETE | `/tasks/{id}` | Delete a task |

## Example requests

Get all tasks:

```bash
curl http://127.0.0.1:8000/tasks
```

Get one task:

```bash
curl http://127.0.0.1:8000/tasks/1
```

Create a task:

```bash
curl -X POST http://127.0.0.1:8000/tasks ^
  -H "Content-Type: application/json" ^
  -d "{\"title\":\"Finish FlyRank assignment\"}"
```

Update a task:

```bash
curl -X PUT http://127.0.0.1:8000/tasks/1 ^
  -H "Content-Type: application/json" ^
  -d "{\"title\":\"Finish FlyRank assignment\",\"done\":true}"
```

Delete a task:

```bash
curl -X DELETE http://127.0.0.1:8000/tasks/1
```

## Database

The database file is:

```text
tasks.db
```

It is created automatically in the project directory when the application starts.

The table is:

```sql
CREATE TABLE tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    done BOOLEAN NOT NULL DEFAULT 0
);
```

Three example tasks are inserted only when the table is empty. Restarting the server does not duplicate them.

## Example SQL used in Stage 4

List all tasks:

```sql
SELECT * FROM tasks;
```

Completed tasks:

```sql
SELECT * FROM tasks WHERE done = 1;
```

Count tasks:

```sql
SELECT COUNT(*) FROM tasks;
```

## Persistence check

1. Start the server.
2. Create a task with `POST /tasks`.
3. Stop the server.
4. Start it again.
5. Run `GET /tasks`.
6. The task is still present because it is stored in `tasks.db`.

## DB Browser for SQLite screenshot

Open `tasks.db` in DB Browser for SQLite and take a screenshot showing the `tasks` table and its rows. Add that screenshot to the repository as requested by the assignment.

## Git stage commits

Use one commit per assignment stage:

```text
Stage 0: create SQLite database
Stage 1: database read endpoints
Stage 2: insert into database
Stage 3: update and delete with SQL
Stage 4: explored SQLite
Stage 5: database documentation
```

The optional AI rematch and extra endpoints are intentionally not included because they are not required for the core assignment.

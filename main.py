from fastapi import FastAPI, Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel

import repository


app = FastAPI(title="Task CRUD API")


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    return JSONResponse(
        status_code=status.HTTP_400_BAD_REQUEST,
        content={"error": "Invalid request body"},
    )


class TaskCreate(BaseModel):
    title: str


class TaskUpdate(BaseModel):
    title: str
    done: bool


@app.on_event("startup")
def startup():
    repository.init_db()


def row_to_task(row):
    return {
        "id": row["id"],
        "title": row["title"],
        "done": bool(row["done"]),
    }


def not_found():
    return JSONResponse(
        status_code=status.HTTP_404_NOT_FOUND,
        content={"error": "Task not found"},
    )


def bad_request(message):
    return JSONResponse(
        status_code=status.HTTP_400_BAD_REQUEST,
        content={"error": message},
    )


@app.get("/tasks")
def get_tasks():
    rows = repository.get_all_tasks()
    return [row_to_task(row) for row in rows]


@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    row = repository.get_task(task_id)

    if row is None:
        return not_found()

    return row_to_task(row)


@app.post("/tasks", status_code=status.HTTP_201_CREATED)
def create_task(task: TaskCreate):
    title = task.title.strip()

    if not title:
        return bad_request("Title is required")

    row = repository.create_task(title)

    return row_to_task(row)


@app.put("/tasks/{task_id}")
def update_task(task_id: int, task: TaskUpdate):
    title = task.title.strip()

    if not title:
        return bad_request("Title is required")

    row = repository.update_task(task_id, title, task.done)

    if row is None:
        return not_found()

    return row_to_task(row)


@app.delete("/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: int):
    deleted = repository.delete_task(task_id)

    if not deleted:
        return not_found()

    return None
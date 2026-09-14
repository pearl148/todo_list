import os
from fastapi import FastAPI, HTTPException, Response
from fastapi.responses import JSONResponse
from pydantic import BaseModel
import psycopg
from dotenv import load_dotenv

load_dotenv()
DATABASE_URL = os.environ["DATABASE_URL"]

app = FastAPI()
conn = psycopg.connect(DATABASE_URL, autocommit=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS tasks(
               id SERIAL PRIMARY KEY,
               title TEXT NOT NULL,
               done BOOLEAN NOT NULL
)""")
conn.commit()

cursor.execute("SELECT COUNT(*) from tasks")
count = cursor.fetchone()[0]
if count == 0:
    sample_tasks = [
        ("Complete assignment", False),
        ("Grocery Shopping", True),
        ("Study Python", False),
    ]
    cursor.executemany("INSERT INTO tasks (title,done) VALUES (%s,%s)", sample_tasks)
    conn.commit()

class TaskCreate(BaseModel):
    title: str | None = None
    done: bool | None = None

@app.get("/")
def read_root():
    return { "name": "Task API", "version": "1.0", "endpoints": ["/tasks"] }

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.get("/tasks")
def get_tasks():
    cursor.execute("SELECT * FROM tasks")
    rows = cursor.fetchall()
    tasks = []
    for row in rows:
        tasks.append({
            "id": row[0],
            "title": row[1],
            "done": bool(row[2])
        })
    return tasks

@app.get("/tasks/{id}")
def get_task(id: int):
    cursor.execute("SELECT * FROM tasks WHERE id=%s", (id,))
    row = cursor.fetchone()
    if row is None:
        return JSONResponse(status_code=404, content={"error": "Task not found"})
    return {
        "id": row[0],
        "title": row[1],
        "done": bool(row[2])
    }
#creating tasks
@app.post("/tasks", status_code=201)
def create_task(task: TaskCreate):
    if task.title is None or task.title.strip() == "":
        return JSONResponse(status_code=400, content={"error": "Title is required"})

    cursor.execute(
        "INSERT INTO tasks(title,done) VALUES (%s,%s) RETURNING id",
        (task.title, False)
    )
    new_id = cursor.fetchone()[0]
    conn.commit()

    return {
        "id": new_id,
        "title": task.title,
        "done": False
    }

@app.put("/tasks/{id}")
def update_task(id: int, task: TaskCreate):
    if task.title is None or task.title.strip() == "":
        return JSONResponse(status_code=400, content={"error": "Title is required"})

    cursor.execute(
        "UPDATE tasks SET title = %s, done=%s WHERE id=%s",
        (task.title, bool(task.done), id)
    )
    conn.commit()

    if cursor.rowcount == 0:
        return JSONResponse(status_code=404, content={"error": "Task not found"})
    return {
        "id": id,
        "title": task.title,
        "done": task.done
    }

@app.delete("/tasks/{id}", status_code=204)
def delete_task(id: int):
    cursor.execute("DELETE FROM tasks WHERE id=%s", (id,))
    conn.commit()

    if cursor.rowcount == 0:
        return JSONResponse(status_code=404, content={"error": "Task not found"})
    return Response(status_code=204)
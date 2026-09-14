# CRUD Task API

A simple RESTful CRUD API built with FastAPI.

This project demonstrates the basic CRUD operations on an in-memory list of tasks:
- Create a task
- Read all tasks or a single task
- Update a task
- Delete a task

The API includes input validation, appropriate HTTP status codes, and JSON error responses. Data is stored in memory, so it is reset whenever the server restarts.

## Why SQLite?

SQLite was chosen because it is lightweight, serverless, easy to set up, and ideal for small CRUD applications. It stores data in a single file and requires no separate database server.

## Database

The database file is named `tasks.db` and is automatically created in the project's root directory when the application starts.
<img width="1033" height="776" alt="Screenshot from 2026-07-27 18-46-40" src="https://github.com/user-attachments/assets/687895c8-ff0c-47f5-92a8-9e3b467e63fb" />

## Run the project

```bash
pip install fastapi uvicorn
uvicorn main:app --reload
```

The API will be available at:

http://localhost:8000

Swagger documentation:

http://localhost:8000/docs
<img width="982" height="4295" alt="localhost_8000_docs" src="https://github.com/user-attachments/assets/83539a1b-4560-4bd7-aa0b-c9b682d67aa0" />

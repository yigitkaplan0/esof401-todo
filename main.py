import json, logging
from fastapi import FastAPI, HTTPException
from prometheus_fastapi_instrumentator import Instrumentator

logging.basicConfig(level=logging.INFO, format="%(message)s")
app = FastAPI()
Instrumentator().instrument(app).expose(app)

todos = []

def log(level, msg):
    logging.log(level, json.dumps({
        "level": logging.getLevelName(level),
        "student_id": "20232022916",
        "msg": msg,
    }))

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/todos")
def list_todos():
    log(logging.INFO, "todos listed")
    return todos

@app.post("/todos")
def add_todo(title: str):
    if not title.strip():
        log(logging.WARNING, "empty title")
        raise HTTPException(400, "title is empty")
    todos.append(title)
    log(logging.INFO, "todo added")
    return {"title": title}

@app.get("/error")
def error_test():
    log(logging.ERROR, "test error occurred")
    raise HTTPException(500, "test error")            
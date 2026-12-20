# Starter Code for Building REST APIs with FastAPI

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class Task(BaseModel):
    title: str
    completed: bool = False


# Store tasks in memory
# Each task should include an id, title, and completed status.
tasks = []


@app.get("/")
def read_root():
    # TODO: Return a welcome message.
    pass


@app.get("/tasks")
def get_tasks():
    # TODO: Return all tasks.
    pass


@app.post("/tasks")
def create_task(task: Task):
    # TODO: Add the task to the list and return it.
    pass


@app.put("/tasks/{task_id}")
def update_task(task_id: int, task: Task):
    # TODO: Find the task by ID and update it.
    pass


@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    # TODO: Find the task by ID and remove it.
    pass

# 📘 Assignment: Building REST APIs with FastAPI

## 🎯 Objective

Build a small task API with FastAPI and learn how routes, HTTP methods, request data, and JSON responses work together.

## 📝 Tasks

### 🛠️ Start the FastAPI Application

#### Description
Create a FastAPI app that provides a basic welcome endpoint.

#### Requirements
Completed program should:

- Import `FastAPI` and create an app instance.
- Define a `GET` route at `/` that returns a welcome message.
- Return JSON using a Python dictionary.
- Run locally with `uvicorn main:app --reload`.

### 🛠️ Create a Pydantic Task Model

#### Description
Use Pydantic to define the shape of a task submitted to the API.

#### Requirements
Completed program should:

- Import `BaseModel` from `pydantic`.
- Define a `Task` model with a string `title` field and a boolean `completed` field.
- Give `completed` a default value of `False`.
- Validate that task data is accepted as an instance of `Task`.

### 🛠️ Add Task Endpoints

#### Description
Build routes that allow students to create and retrieve task resources.

#### Requirements
Completed program should:

- Store tasks in an in-memory list.
- Define a `GET` route at `/tasks` that returns all tasks.
- Define a `POST` route at `/tasks` that accepts a `Task` in the request body.
- Return the newly created task as the response for `POST /tasks`.
- Example request body:
  ```json
  {
    "title": "Finish the FastAPI assignment",
    "completed": false
  }
  ```

### 🛠️ Update and Delete a Task

#### Description
Add endpoint behavior for managing one task by its numeric ID.

#### Requirements
Completed program should:

- Define a `PUT` route at `/tasks/{task_id}` that updates an existing task.
- Define a `DELETE` route at `/tasks/{task_id}` that removes an existing task.
- Return an appropriate JSON response when the requested task ID does not exist.
- Example successful response:
  ```json
  {
    "id": 1,
    "title": "Finish the FastAPI assignment",
    "completed": true
  }
  ```

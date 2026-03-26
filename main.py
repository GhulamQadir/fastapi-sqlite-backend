from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from task_service.task import TaskService
from database import Database


app = FastAPI()
service = TaskService()
db = Database()


# Pydantic model to validate the incoming request data for creating a task
class TaskCreate(BaseModel):
    name: str
    description: str


@app.post("/")
def add_task(taskInput: TaskCreate):
    """Route to create a new task in the database."""
    service.add_task(taskInput.name, taskInput.description)
    return {"message": "Task successfully add ho gaya hai!", "status": "success"}


@app.get("/tasks")
def read_tasks():
    """Route to fetch all tasks. Uses a generator for memory efficiency."""
    try:
        tasks_count = service.get_tasks_count()
        if tasks_count == 0:
            return {"message": "Your Task List is currently empty", "tasks": []}
        return {
            "message": "Successfully fetched all tasks",
            "tasks": service.get_all_tasks(),
        }
    except Exception as e:
        # Catch any database or server-side errors
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")


@app.put("/tasks/update")
def update_task_route(id: float, new_name: str):
    """Route to update a task's name based on its unique Float ID."""
    rows_affected = service.update_task(id, new_name)

    # If rowcount is 0, it means the ID provided doesn't exist in the DB
    if rows_affected == 0:
        raise HTTPException(status_code=404, detail="Task not found with this id")

    return {
        "message": f"Task updated successfully. Total records affected: {rows_affected}"
    }


@app.delete("/tasks/{task_id}")
def delete_task_route(task_id: float):
    """Route to delete a specific task using its ID as a path parameter."""
    rows_affected = service.delete_task(task_id)

    if rows_affected == 0:
        raise HTTPException(status_code=404, detail="Task not found")

    return {"message": f"Task with ID {task_id} deleted successfully"}

# Exercise 1: To-Do List API
from fastapi import FastAPI
from pydantic import BaseModel

# Run this with: uvicorn todo_api:app --reload

app = FastAPI()

# In-memory database
todos = []

class Todo(BaseModel):
    title: str
    completed: bool = False

@app.get("/todos")
def get_todos():
    return todos

@app.post("/todos")
def add_todo(todo: Todo):
    # TODO: Add the todo to the list
    return {"message": "Added"}

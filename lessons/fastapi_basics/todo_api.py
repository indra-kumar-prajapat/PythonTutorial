# In-memory todo CRUD; data resets when the process restarts.
from queue import Queue

from fastapi import FastAPI, Body, Header, Query
from pydantic import BaseModel

app = FastAPI()

todos = []


class Todo(BaseModel):
    id:int
    title:str
    completed:bool

@app.post("/create-todo")
def create_todo(todo: Todo, name:str):
    todos.append(todo)
    return {
        "message" : "To-do created",
        "data" : todo
    }

@app.get("/todos")
def grt_todos():
    return {
        "message" : "Todo List get success!",
        "data" : todos
    }

@app.get("/todos/{todo_id}")
def get_todo_details(todo_id : int):
    for todo in todos:
        if todo.id == todo_id:
            return {
                "message": "Data get success!",
                "data": todo
            }
    return {
            "message": "Data get failed!",
            "data": None
        }

@app.put("/update-todo/{todo_id}")
def update_todo(todo_id : int, todo : Todo):
     # isUpdated = false;
    for index,item in enumerate(todos):
        if item.id == todo_id:
            todos[index] = todo
            return {
                "message" : "Todo updated success!",
                "data": todos[index]
            }
    return {
        "message" : "No Item Found"
    }

@app.delete("/todo/{todo_id}")
def delete_todo(todo_id: int):
    for index,todo in enumerate(todos):
        if todo.id == todo_id:
            todos.pop(index)
            return {
                "message": "TODO deleted successfully!"
            }
    return {
        "error": "No Item found!!"
    }
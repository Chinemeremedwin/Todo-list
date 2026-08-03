from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing  import Literal

app = FastAPI()

#Todo Model
class Todo(BaseModel):
    title: str
    description: str
    status: Literal["pending", "in-progress", "completed"]

# List to store todos
todos = []

#1. Get all todos
@ app.get("/todos")
def get_todos():
    return todos

#2. Get a single todo by  ID

@app.get("/todos/{id}")
def get_todo(id:int):
    if id < 0 or id >= len(todos):
     raise   HTTPException(status_code=404, detail= ("Todo not found"))
    return todos[id]

#3. POST - Create a new todo
@app.post("/todos")
def create_todo(todo:Todo):
    todos.append(todo)
    return {
        "message": "Todo created successfully",
        "todo": todo
    }

#4. PUT - UPDATE A todo
@app.put("/todos/{id}")
def update_todo(id: int, updated_todo:Todo):
    if id < 0 or id >= len(todos):
        raise HTTPException(status_code=404, detail= ("Todo not found"))
    todos[id] = updated_todo
    return {
           "message": "Todo updatd successfully",
           "todo": updated_todo
        }
#5 Delete- Delete a todo
@app.delete("/todo/{id}")
def delete_todo(id:int):
    if id < 0 or id>=len(todos):
        raise HTTPException(status_code=404, detail= "Todo not found")
    deleted = todos.pop(id)  
    return {
        "message": "Todo deleted successfully",
        "deleted_todo": deleted                    
    }





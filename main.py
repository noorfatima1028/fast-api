from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

todo_list = []

class Todo(BaseModel):
    id: int
    title: str
    completed: bool = False

@app.post("/todos")
def create_todo(todo: Todo):
    todos.append(todo)
    return {"message": "Todo created successfully", "todo": todo}
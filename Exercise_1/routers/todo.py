from typing import Annotated
from itertools import count

from fastapi import HTTPException, Path, Query, APIRouter

todo_id_counter = count(3) # Start counting from 3 since we already have two todos
TODOS = [ {
    "id": 1,
    "title": "Learn FastAPI",
    "description": "Learn FastAPI to build APIs with Python",
    "priority": 5,
    "complete": False
},
{
    "id": 2,
    "title": "Learn Python",
    "description": "Learn Python to build APIs with FastAPI",
    "priority": 4,
    "complete": False
} ]

router = APIRouter(prefix="/todos", tags=["todos"])

@router.get("", status_code=200)
async def read_all_todos(priority: Annotated[int | None, Query(gt=0, lt=6)] = None, complete: Annotated[bool | None, Query()] = None):
    filtered_todos = TODOS
    if priority is not None:
        filtered_todos = [todo for todo in filtered_todos if todo["priority"] == priority]
    if complete is not None:
        filtered_todos = [todo for todo in filtered_todos if todo["complete"] == complete]
    return filtered_todos

@router.get("/{todo_id}")
async def read_todo_by_id(todo_id: int = Path(gt=0)):
    for todo in TODOS:
        if todo["id"] == todo_id:
            return todo
    raise HTTPException(status_code=404, detail="Todo entry not found")

@router.post("", status_code=201)
async def create_todo(todo: dict):
    new_todo = {
        "id": next(todo_id_counter),
        "title": todo["title"],
        "description": todo["description"],
        "priority": todo["priority"],
        "complete": todo["complete"]
    }
    TODOS.append(new_todo)
    return new_todo

@router.put("/{todo_id}", status_code=204)
async def update_todo(todo: dict, todo_id: int = Path(gt=0)):
    todo_changed = False
    for i in range(len(TODOS)):
        if TODOS[i]["id"] == todo_id:
            TODOS[i] = {
                "id": todo_id,
                "title": todo["title"],
                "description": todo["description"],
                "priority": todo["priority"],
                "complete": todo["complete"]
            }
            todo_changed = True
    if not todo_changed:
        raise HTTPException(status_code=404, detail="Todo entry not found")

@router.delete("/{todo_id}", status_code=204)
async def delete_todo(todo_id: int = Path(gt=0)):
    for i in range(len(TODOS)):
        if TODOS[i]["id"] == todo_id:
            TODOS.pop(i)
            return
    raise HTTPException(status_code=404, detail="Todo entry not found")
    

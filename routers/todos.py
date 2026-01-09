from fastapi import APIRouter, HTTPException, status
from models.todo import Todo, TodoCreate
from typing import List

router = APIRouter()

# Fake database (in-memory) - sau này thay bằng DB thật
fake_todo_db: List[Todo] = []

@router.get("/", response_model=List[Todo])
def get_all_todos():
    return fake_todo_db

@router.post("/", response_model=Todo,  status_code=status.HTTP_201_CREATED)
def create_todo(todo: TodoCreate):
    new_todo = Todo(**todo.model_dump())
    fake_todo_db.append(new_todo)
    return new_todo

@router.get("/{todo_id}", response_model=Todo)
def delete_todo(todo_id:str):
    for i, todo in enumerate(fake_todo_db):
        if todo.id == todo_id:
            fake_todo_db.pop(i)
            return 
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)

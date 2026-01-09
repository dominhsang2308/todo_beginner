from pydantic import BaseModel, Field
from datetime import datetime
from uuid import uuid4

class TodoBase(BaseModel):
    title: str = Field(..., min_length=1, max_length=100)
    description:str | None = None
    completed:bool = False

class TodoCreate(TodoBase):
    pass

class Todo(TodoBase):
    id:str = Field(default_factory=lambda:str(uuid4()))
    created_at: datetime = Field(default_factory=datetime.utcnow)

    class Config:
        from_attributes = True
    

    
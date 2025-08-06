from pydantic import BaseModel, Field
from datetime import datetime

class Todo(BaseModel):
    id: str
    title: str
    description: str
    completed: bool = False
    is_deleted: bool = False
    creation: int = Field(default_factory=lambda: int(datetime.now().timestamp()))
    updated: int = Field(default_factory=lambda: int(datetime.now().timestamp()))

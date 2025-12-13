from typing import List, Optional
from sqlmodel import Field, Relationship, SQLModel
import uuid
from datetime import datetime


class User(SQLModel, table=True):
    id: str = Field(default=None, primary_key=True)
    tasks: List["Task"] = Relationship(back_populates="user")


class Task(SQLModel, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    user_id: str = Field(foreign_key="user.id")
    title: str
    description: Optional[str] = None
    completed: bool = False
    created_at: datetime = Field(default_factory=datetime.utcnow, nullable=False)
    updated_at: datetime = Field(default_factory=datetime.utcnow, nullable=False)

    user: User = Relationship(back_populates="tasks")

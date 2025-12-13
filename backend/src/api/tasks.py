from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session
from ..services import task_service
from ..models.task import Task
from ..db import get_session
import uuid

router = APIRouter()


@router.post("/api/{user_id}/tasks", response_model=Task)
def create_task_endpoint(user_id: str, task: Task, session: Session = Depends(get_session)):
    return task_service.create_task(session, task.title, task.description, user_id)


@router.get("/api/{user_id}/tasks", response_model=List[Task])
def get_tasks_endpoint(user_id: str, session: Session = Depends(get_session)):
    return task_service.get_tasks_by_user(session, user_id)


@router.get("/api/{user_id}/tasks/{task_id}", response_model=Task)
def get_task_endpoint(user_id: str, task_id: uuid.UUID, session: Session = Depends(get_session)):
    task = task_service.get_task_by_id(session, task_id, user_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task


@router.put("/api/{user_id}/tasks/{task_id}", response_model=Task)
def update_task_endpoint(user_id: str, task_id: uuid.UUID, task: Task, session: Session = Depends(get_session)):
    updated_task = task_service.update_task(session, task_id, task.title, task.description, user_id)
    if not updated_task:
        raise HTTPException(status_code=404, detail="Task not found")
    return updated_task


@router.delete("/api/{user_id}/tasks/{task_id}")
def delete_task_endpoint(user_id: str, task_id: uuid.UUID, session: Session = Depends(get_session)):
    task_service.delete_task(session, task_id, user_id)
    return {"message": "Task deleted successfully"}


@router.patch("/api/{user_id}/tasks/{task_id}/complete", response_model=Task)
def complete_task_endpoint(user_id: str, task_id: uuid.UUID, session: Session = Depends(get_session)):
    task = task_service.complete_task(session, task_id, user_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task

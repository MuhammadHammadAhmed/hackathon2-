from typing import List
from sqlmodel import Session, select
from ..models.task import Task, User
import uuid


def create_task(session: Session, title: str, description: str, user_id: str) -> Task:
    user = session.get(User, user_id)
    if not user:
        user = User(id=user_id)
        session.add(user)
        session.commit()
        session.refresh(user)

    task = Task(title=title, description=description, user_id=user_id)
    session.add(task)
    session.commit()
    session.refresh(task)
    return task


def get_tasks_by_user(session: Session, user_id: str) -> List[Task]:
    statement = select(Task).where(Task.user_id == user_id)
    tasks = session.exec(statement).all()
    return tasks


def get_task_by_id(session: Session, task_id: uuid.UUID, user_id: str) -> Task:
    statement = select(Task).where(Task.id == task_id, Task.user_id == user_id)
    task = session.exec(statement).first()
    return task


def update_task(session: Session, task_id: uuid.UUID, title: str, description: str, user_id: str) -> Task:
    task = get_task_by_id(session, task_id, user_id)
    if task:
        task.title = title
        task.description = description
        session.add(task)
        session.commit()
        session.refresh(task)
    return task


def delete_task(session: Session, task_id: uuid.UUID, user_id: str):
    task = get_task_by_id(session, task_id, user_id)
    if task:
        session.delete(task)
        session.commit()


def complete_task(session: Session, task_id: uuid.UUID, user_id: str) -> Task:
    task = get_task_by_id(session, task_id, user_id)
    if task:
        task.completed = not task.completed
        session.add(task)
        session.commit()
        session.refresh(task)
    return task

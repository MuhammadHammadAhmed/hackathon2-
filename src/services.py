"""Service layer for the Todo application."""
import pickle
from typing import List
from src.models import Task

class TodoService:
    """Manages the in-memory list of tasks."""

    def __init__(self, filepath=".todos.pkl"):
        """Initializes the TodoService, loading from a file if it exists."""
        self._filepath = filepath
        self._tasks: List[Task] = []
        self._next_id = 1
        self._load()

    def _load(self):
        """Loads tasks from the file."""
        try:
            with open(self._filepath, "rb") as f:
                data = pickle.load(f)
                self._tasks = data["tasks"]
                self._next_id = data["next_id"]
        except FileNotFoundError:
            pass # No-op if file doesn't exist yet

    def _save(self):
        """Saves tasks to the file."""
        with open(self._filepath, "wb") as f:
            data = {"tasks": self._tasks, "next_id": self._next_id}
            pickle.dump(data, f)

    def add_task(self, description: str) -> Task:
        """Adds a new task to the list."""
        task = Task(id=self._next_id, description=description, status="pending")
        self._tasks.append(task)
        self._next_id += 1
        self._save()
        return task

    def get_all_tasks(self) -> List[Task]:
        """Returns all tasks."""
        return self._tasks

    def update_task(self, task_id: int, new_description: str) -> Task | None:
        """Updates a task's description."""
        for task in self._tasks:
            if task.id == task_id:
                task.description = new_description
                self._save()
                return task
        return None

    def mark_task_as_complete(self, task_id: int) -> Task | None:
        """Marks a task as complete."""
        for task in self._tasks:
            if task.id == task_id:
                task.status = "complete"
                self._save()
                return task
        return None

    def delete_task(self, task_id: int) -> bool:
        """Deletes a task by its ID."""
        task_found = False
        for i, task in enumerate(self._tasks):
            if task.id == task_id:
                del self._tasks[i]
                task_found = True
                break
        
        if task_found:
            self._save()
            return True
        return False
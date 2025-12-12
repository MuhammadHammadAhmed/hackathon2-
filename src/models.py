"""Data models for the Todo application."""
from dataclasses import dataclass

@dataclass
class Task:
    """Represents a single todo item."""
    id: int
    description: str
    status: str
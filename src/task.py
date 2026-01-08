"""
Task class for the Todo Console Application
"""
from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class Task:
    """
    Represents a single task in the todo application
    """
    id: int
    title: str
    description: str = ""
    completed: bool = False
    created_at: datetime = None

    def __post_init__(self):
        if self.created_at is None:
            self.created_at = datetime.now()

    def __str__(self):
        status = "X" if self.completed else "O"
        return f"[{status}] {self.id}. {self.title} - {self.description}"
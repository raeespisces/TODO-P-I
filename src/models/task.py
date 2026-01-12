"""
Task model representing a single todo item.
"""
from dataclasses import dataclass
from typing import Optional


@dataclass
class Task:
    """
    Represents a single todo item.

    Attributes:
        id: Unique identifier (integer)
        title: Task title (string, required)
        description: Task description (string, optional)
        status: Completion status (boolean, default: False/incomplete)
    """
    id: int
    title: str
    description: Optional[str] = ""
    status: bool = False

    def __post_init__(self):
        """Validate required fields after initialization."""
        if not self.title or not self.title.strip():
            raise ValueError("Title is required and cannot be empty")

        if len(self.title) > 200:
            raise ValueError("Title must be at most 200 characters")

        if self.description and len(self.description) > 1000:
            raise ValueError("Description must be at most 1000 characters")

    def __str__(self):
        """String representation for display purposes."""
        status_str = "COMPLETE" if self.status else "INCOMPLETE"
        return f"{self.id}. [{status_str}] {self.title} - {self.description}"

    def validate(self):
        """Validate the task attributes."""
        if not self.title or not self.title.strip():
            raise ValueError("Title is required and cannot be empty")

        if len(self.title) > 200:
            raise ValueError("Title must be at most 200 characters")

        if self.description and len(self.description) > 1000:
            raise ValueError("Description must be at most 1000 characters")
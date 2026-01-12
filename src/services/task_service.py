"""
Task service for managing in-memory task storage and operations.
"""
from typing import Dict, List, Optional
from ..models.task import Task


class TaskService:
    """
    Manages the in-memory storage of tasks and implements all business logic
    for task operations including add, list, update, delete, complete, incomplete.
    """
    
    def __init__(self):
        """Initialize the task service with an empty storage dictionary."""
        self._tasks: Dict[int, Task] = {}
        self._next_id = 1

    def _generate_id(self) -> int:
        """Generate a unique ID for a new task."""
        new_id = self._next_id
        self._next_id += 1
        return new_id

    def add_task(self, title: str, description: Optional[str] = "") -> Task:
        """
        Add a new task with the given title and optional description.

        Args:
            title: Task title (required)
            description: Task description (optional)

        Returns:
            The newly created Task object
        """
        # Validate the title before creating the task
        if not title or not title.strip():
            raise ValueError("Title is required and cannot be empty")

        if len(title) > 200:
            raise ValueError("Title must be at most 200 characters")

        if description and len(description) > 1000:
            raise ValueError("Description must be at most 1000 characters")

        task_id = self._generate_id()
        task = Task(id=task_id, title=title, description=description, status=False)
        self._tasks[task_id] = task
        return task

    def list_tasks(self) -> List[Task]:
        """
        List all tasks in the system.
        
        Returns:
            A list of all Task objects
        """
        return list(self._tasks.values())

    def get_task(self, task_id: int) -> Optional[Task]:
        """
        Get a specific task by its ID.
        
        Args:
            task_id: The ID of the task to retrieve
            
        Returns:
            The Task object if found, None otherwise
        """
        return self._tasks.get(task_id)

    def update_task(self, task_id: int, title: str, description: Optional[str] = "") -> Optional[Task]:
        """
        Update an existing task with new title and/or description.

        Args:
            task_id: The ID of the task to update
            title: New task title
            description: New task description (optional)

        Returns:
            The updated Task object if successful, None if task not found
        """
        if task_id not in self._tasks:
            return None

        # Validate the new title before updating
        if not title or not title.strip():
            raise ValueError("Title is required and cannot be empty")

        if len(title) > 200:
            raise ValueError("Title must be at most 200 characters")

        if description and len(description) > 1000:
            raise ValueError("Description must be at most 1000 characters")

        # Create a new task object with updated values
        updated_task = Task(id=task_id, title=title, description=description, status=self._tasks[task_id].status)
        self._tasks[task_id] = updated_task
        return updated_task

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by its ID.
        
        Args:
            task_id: The ID of the task to delete
            
        Returns:
            True if the task was deleted, False if task not found
        """
        if task_id not in self._tasks:
            return False
            
        del self._tasks[task_id]
        return True

    def mark_complete(self, task_id: int) -> bool:
        """
        Mark a task as complete.
        
        Args:
            task_id: The ID of the task to mark as complete
            
        Returns:
            True if the task was marked complete, False if task not found
        """
        if task_id not in self._tasks:
            return False
            
        self._tasks[task_id].status = True
        return True

    def mark_incomplete(self, task_id: int) -> bool:
        """
        Mark a task as incomplete.
        
        Args:
            task_id: The ID of the task to mark as incomplete
            
        Returns:
            True if the task was marked incomplete, False if task not found
        """
        if task_id not in self._tasks:
            return False
            
        self._tasks[task_id].status = False
        return True
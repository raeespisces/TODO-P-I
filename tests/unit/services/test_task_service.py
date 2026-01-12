"""
Unit tests for TaskService methods.
"""
import pytest
from src.services.task_service import TaskService


def test_add_task_creates_new_task():
    """Test that add_task creates a new task with correct properties."""
    service = TaskService()

    task = service.add_task("Test Task", "Test Description")

    # Verify the task was created with correct properties
    assert task.id == 1
    assert task.title == "Test Task"
    assert task.description == "Test Description"
    assert task.status is False  # Default status is incomplete


def test_add_task_generates_unique_ids():
    """Test that add_task generates unique IDs for each task."""
    service = TaskService()

    task1 = service.add_task("Task 1", "Description 1")
    task2 = service.add_task("Task 2", "Description 2")

    # Verify that IDs are unique and sequential
    assert task1.id == 1
    assert task2.id == 2
    assert task1.id != task2.id


def test_add_task_fails_with_empty_title():
    """Test that add_task raises ValueError when title is empty."""
    service = TaskService()

    with pytest.raises(ValueError, match="Title is required"):
        service.add_task("", "Description")


def test_add_task_fails_with_whitespace_only_title():
    """Test that add_task raises ValueError when title contains only whitespace."""
    service = TaskService()

    with pytest.raises(ValueError, match="Title is required"):
        service.add_task("   ", "Description")


def test_add_task_fails_with_long_title():
    """Test that add_task raises ValueError when title exceeds 200 characters."""
    service = TaskService()
    long_title = "A" * 201

    with pytest.raises(ValueError, match="Title must be at most 200 characters"):
        service.add_task(long_title, "Description")


def test_list_tasks_returns_all_tasks():
    """Test that list_tasks returns all tasks in the service."""
    service = TaskService()

    task1 = service.add_task("Task 1", "Description 1")
    task2 = service.add_task("Task 2", "Description 2")
    task3 = service.add_task("Task 3", "Description 3")

    tasks = service.list_tasks()

    # Verify that all tasks are returned
    assert len(tasks) == 3
    assert task1 in tasks
    assert task2 in tasks
    assert task3 in tasks


def test_list_tasks_returns_empty_list_when_no_tasks():
    """Test that list_tasks returns an empty list when no tasks exist."""
    service = TaskService()

    tasks = service.list_tasks()

    # Verify that an empty list is returned
    assert len(tasks) == 0
    assert tasks == []


def test_get_task_returns_correct_task():
    """Test that get_task returns the correct task by ID."""
    service = TaskService()

    task = service.add_task("Test Task", "Test Description")

    retrieved_task = service.get_task(task.id)

    # Verify that the correct task is returned
    assert retrieved_task is not None
    assert retrieved_task.id == task.id
    assert retrieved_task.title == task.title
    assert retrieved_task.description == task.description
    assert retrieved_task.status == task.status


def test_get_task_returns_none_for_nonexistent_task():
    """Test that get_task returns None when task doesn't exist."""
    service = TaskService()

    retrieved_task = service.get_task(999)

    # Verify that None is returned
    assert retrieved_task is None


def test_update_task_modifies_existing_task():
    """Test that update_task modifies an existing task."""
    service = TaskService()

    original_task = service.add_task("Original Title", "Original Description")

    updated_task = service.update_task(original_task.id, "Updated Title", "Updated Description")

    # Verify that the task was updated
    assert updated_task is not None
    assert updated_task.id == original_task.id
    assert updated_task.title == "Updated Title"
    assert updated_task.description == "Updated Description"
    # Status should remain unchanged
    assert updated_task.status == original_task.status


def test_update_task_preserves_status():
    """Test that update_task preserves the status of the task."""
    service = TaskService()

    original_task = service.add_task("Original Title", "Original Description")
    # Mark the task as complete
    service.mark_complete(original_task.id)

    updated_task = service.update_task(original_task.id, "Updated Title", "Updated Description")

    # Verify that the status is preserved
    assert updated_task.status is True  # Should still be complete


def test_update_task_returns_none_for_nonexistent_task():
    """Test that update_task returns None when task doesn't exist."""
    service = TaskService()

    result = service.update_task(999, "New Title", "New Description")

    # Verify that None is returned
    assert result is None


def test_update_task_fails_with_empty_title():
    """Test that update_task raises ValueError when new title is empty."""
    service = TaskService()

    task = service.add_task("Original Title", "Original Description")

    with pytest.raises(ValueError, match="Title is required"):
        service.update_task(task.id, "", "New Description")


def test_update_task_fails_with_long_title():
    """Test that update_task raises ValueError when new title exceeds 200 characters."""
    service = TaskService()
    long_title = "A" * 201

    task = service.add_task("Original Title", "Original Description")

    with pytest.raises(ValueError, match="Title must be at most 200 characters"):
        service.update_task(task.id, long_title, "New Description")


def test_mark_complete_sets_task_status_to_true():
    """Test that mark_complete sets the task status to True."""
    service = TaskService()

    task = service.add_task("Test Task", "Test Description")

    result = service.mark_complete(task.id)

    # Verify that the operation was successful and status is updated
    assert result is True
    assert task.status is True


def test_mark_complete_returns_false_for_nonexistent_task():
    """Test that mark_complete returns False when task doesn't exist."""
    service = TaskService()

    result = service.mark_complete(999)

    # Verify that False is returned
    assert result is False


def test_mark_incomplete_sets_task_status_to_false():
    """Test that mark_incomplete sets the task status to False."""
    service = TaskService()

    task = service.add_task("Test Task", "Test Description")
    # First mark as complete
    service.mark_complete(task.id)

    result = service.mark_incomplete(task.id)

    # Verify that the operation was successful and status is updated
    assert result is True
    assert task.status is False


def test_mark_incomplete_returns_false_for_nonexistent_task():
    """Test that mark_incomplete returns False when task doesn't exist."""
    service = TaskService()

    result = service.mark_incomplete(999)

    # Verify that False is returned
    assert result is False


def test_delete_task_removes_task():
    """Test that delete_task removes the specified task."""
    service = TaskService()
    task = service.add_task("Test Task", "Test Description")

    # Verify the task exists
    assert service.get_task(task.id) is not None

    # Delete the task
    result = service.delete_task(task.id)

    # Verify the result and that the task is gone
    assert result is True
    assert service.get_task(task.id) is None


def test_delete_task_returns_false_for_nonexistent_task():
    """Test that delete_task returns False when task doesn't exist."""
    service = TaskService()

    # Try to delete a non-existent task
    result = service.delete_task(999)

    # Verify the result
    assert result is False


def test_delete_task_only_removes_specified_task():
    """Test that delete_task only removes the specified task."""
    service = TaskService()
    task1 = service.add_task("Task 1", "Description 1")
    task2 = service.add_task("Task 2", "Description 2")

    # Delete only task1
    service.delete_task(task1.id)

    # Verify that task1 is gone but task2 still exists
    assert service.get_task(task1.id) is None
    assert service.get_task(task2.id) is not None
    assert task2.title == "Task 2"


def test_delete_task_allows_id_reuse():
    """Test that after deleting a task, its ID is not reused."""
    service = TaskService()
    task1 = service.add_task("Task 1", "Description 1")
    original_id = task1.id

    # Delete the task
    service.delete_task(task1.id)

    # Add a new task
    task2 = service.add_task("Task 2", "Description 2")

    # Verify that the new task has a different ID
    assert task2.id != original_id


def test_delete_task_from_empty_service():
    """Test that delete_task handles an empty service correctly."""
    service = TaskService()

    # Try to delete a task from an empty service
    result = service.delete_task(1)

    # Verify the result
    assert result is False


def test_delete_all_tasks():
    """Test that deleting all tasks results in an empty service."""
    service = TaskService()
    task1 = service.add_task("Task 1", "Description 1")
    task2 = service.add_task("Task 2", "Description 2")
    task3 = service.add_task("Task 3", "Description 3")

    # Verify all tasks exist
    assert len(service.list_tasks()) == 3

    # Delete all tasks
    service.delete_task(task1.id)
    service.delete_task(task2.id)
    service.delete_task(task3.id)

    # Verify the service is empty
    assert len(service.list_tasks()) == 0
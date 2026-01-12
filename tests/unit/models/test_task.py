"""
Unit tests for Task model validation.
"""
import pytest
from src.models.task import Task


def test_task_creation_with_valid_data():
    """Test creating a task with valid data."""
    task = Task(id=1, title="Test Task", description="Test Description", status=False)
    assert task.id == 1
    assert task.title == "Test Task"
    assert task.description == "Test Description"
    assert task.status is False


def test_task_creation_with_minimal_data():
    """Test creating a task with minimal required data."""
    task = Task(id=1, title="Test Task")
    assert task.id == 1
    assert task.title == "Test Task"
    assert task.description == ""
    assert task.status is False


def test_task_creation_fails_with_empty_title():
    """Test that creating a task with an empty title raises ValueError."""
    with pytest.raises(ValueError, match="Title is required and cannot be empty"):
        Task(id=1, title="", description="Test Description")


def test_task_creation_fails_with_whitespace_only_title():
    """Test that creating a task with whitespace-only title raises ValueError."""
    with pytest.raises(ValueError, match="Title is required and cannot be empty"):
        Task(id=1, title="   ", description="Test Description")


def test_task_creation_fails_with_long_title():
    """Test that creating a task with a title over 200 characters raises ValueError."""
    long_title = "A" * 201
    with pytest.raises(ValueError, match="Title must be at most 200 characters"):
        Task(id=1, title=long_title, description="Test Description")


def test_task_creation_with_long_description():
    """Test that creating a task with a description over 1000 characters raises ValueError."""
    long_description = "A" * 1001
    with pytest.raises(ValueError, match="Description must be at most 1000 characters"):
        Task(id=1, title="Test Task", description=long_description)


def test_task_string_representation():
    """Test the string representation of a task."""
    task = Task(id=1, title="Test Task", description="Test Description", status=False)
    expected = "1. [INCOMPLETE] Test Task - Test Description"
    assert str(task) == expected
    
    # Test with complete status
    task.status = True
    expected = "1. [COMPLETE] Test Task - Test Description"
    assert str(task) == expected
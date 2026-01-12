"""
Contract tests for CLI delete command.
"""
import pytest
from io import StringIO
from unittest.mock import patch
from src.cli.main import TodoCLI


def test_delete_command_removes_task():
    """Test that the delete command removes a task."""
    cli = TodoCLI()

    # Add a task first
    task = cli.task_service.add_task("Test Task", "Test Description")

    # Verify the task exists
    assert cli.task_service.get_task(task.id) is not None

    # Mock the input to simulate user typing 'delete <task_id>'
    with patch('builtins.input', side_effect=[f'delete {task.id}', 'list', 'exit']):
        with patch('sys.stdout', new_callable=StringIO) as mock_stdout:
            cli.run()

            output = mock_stdout.getvalue()

            # Check that the success message was printed
            assert f"Task {task.id} deleted successfully" in output

            # Check that the task no longer appears in the list output
            # Split the output and look for the actual list display
            lines = output.split('\n')
            list_section = False
            for line in lines:
                # Look for lines that represent the task list (format: ID. [STATUS] Title - Description)
                if line.strip().endswith("Test Description") and f"{task.id}." in line:
                    # This line should not exist after deletion
                    assert False, f"Task still appears in list after deletion: {line}"


def test_delete_command_shows_error_for_invalid_task_id():
    """Test that the delete command shows an error for invalid task ID."""
    cli = TodoCLI()

    # Mock the input to simulate user typing 'delete 999' (non-existent task)
    with patch('builtins.input', side_effect=['delete 999', 'exit']):
        with patch('sys.stdout', new_callable=StringIO) as mock_stdout:
            cli.run()

            output = mock_stdout.getvalue()

            # Check that an error message was printed
            assert "Error:" in output
            assert "not found" in output


def test_delete_command_only_removes_specified_task():
    """Test that the delete command only removes the specified task."""
    cli = TodoCLI()

    # Add multiple tasks
    task1 = cli.task_service.add_task("Task 1", "Description 1")
    task2 = cli.task_service.add_task("Task 2", "Description 2")

    # Mock the input to simulate user typing 'delete <task1_id>'
    with patch('builtins.input', side_effect=[f'delete {task1.id}', 'list', 'exit']):
        with patch('sys.stdout', new_callable=StringIO) as mock_stdout:
            cli.run()

            output = mock_stdout.getvalue()

            # Split output to analyze different parts
            lines = output.split('\n')

            # Find the list output (after delete success message)
            list_output_lines = []
            in_list_output = False
            for line in lines:
                if "deleted successfully" in line:
                    in_list_output = True
                    continue
                if in_list_output and line.strip() and not line.startswith("Goodbye"):
                    if line.strip() and not line.startswith("Task") or "deleted successfully" not in line:
                        list_output_lines.append(line)
                elif line.startswith("Goodbye"):
                    break

            # Check that the list output contains Task 2 but not Task 1
            list_output = "\n".join(list_output_lines)
            assert "Task 2" in list_output  # Task 2 should still be in the list
            # Task 1 should not appear in the list output (but may appear in success message)
            # We need to be more specific - check that task1.id doesn't appear in list after deletion
            for line in list_output_lines:
                if line.strip() and not line.startswith("Task") and not line.startswith("Goodbye"):
                    assert f"[INCOMPLETE] Task 1" not in line


def test_delete_command_with_multiple_tasks():
    """Test that the delete command works correctly with multiple tasks."""
    cli = TodoCLI()

    # Add multiple tasks
    task1 = cli.task_service.add_task("Task 1", "Description 1")
    task2 = cli.task_service.add_task("Task 2", "Description 2")
    task3 = cli.task_service.add_task("Task 3", "Description 3")

    # Verify all tasks exist
    assert len(cli.task_service.list_tasks()) == 3

    # Delete task2
    with patch('builtins.input', side_effect=[f'delete {task2.id}', 'list', 'exit']):
        with patch('sys.stdout', new_callable=StringIO) as mock_stdout:
            cli.run()

            output = mock_stdout.getvalue()

            # Check that task2 is gone but others remain in the list output
            lines = output.split('\n')
            list_output = []
            for line in lines:
                # Capture lines that show the task list (they contain the format "ID. [STATUS] Title - Description")
                if '. [' in line and '] ' in line and not 'deleted successfully' in line:
                    list_output.append(line)

            list_str = "\n".join(list_output)
            # Task 1 and Task 3 should still be in the list
            assert "Task 1" in list_str
            assert "Task 3" in list_str
            # Task 2 should not be in the list
            assert "Task 2" not in list_str
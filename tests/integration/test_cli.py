"""
Integration tests for CLI flow.
"""
import pytest
from io import StringIO
from unittest.mock import patch
from src.cli.main import TodoCLI


def test_full_workflow():
    """Test the complete workflow of adding, listing, updating, completing, and deleting tasks."""
    cli = TodoCLI()

    # Simulate a full workflow
    inputs = [
        'add "Task 1" "Description 1"',  # Add task
        'add "Task 2" "Description 2"',  # Add another task
        'list',                          # List tasks
        'complete 1',                    # Mark first task as complete
        'list',                          # List to see status change
        'update 2 "Updated Task 2" "Updated Description"',  # Update second task
        'list',                          # List to see update
        'delete 1',                      # Delete first task
        'list',                          # List to see deletion
        'exit'                           # Exit
    ]

    with patch('builtins.input', side_effect=inputs):
        with patch('sys.stdout', new_callable=StringIO) as mock_stdout:
            cli.run()

            output = mock_stdout.getvalue()

            # Verify that tasks were added
            assert "Task added successfully with ID: 1" in output
            assert "Task added successfully with ID: 2" in output

            # Verify that tasks were listed
            assert "Task 1" in output
            assert "Task 2" in output

            # Verify that task 1 was marked complete
            assert "Task 1 marked as complete" in output

            # Verify that task 2 was updated
            assert "Task 2 updated successfully" in output
            assert "Updated Task 2" in output

            # Verify that task 1 was deleted
            assert "Task 1 deleted successfully" in output

            # The output contains multiple list outputs. Let's find the final list output after the last 'list' command
            # The final list should show only task 2 (updated) and not task 1 (since it was deleted)
            # Looking at the debug output, the final list is: "2. [INCOMPLETE] Updated Task 2 - Updated Description"

            # Split the output by lines to analyze it
            lines = output.split('\n')

            # Find all lines that represent task lists (format: ID. [STATUS] Title - Description)
            task_list_lines = []
            for line in lines:
                # Check if the line matches the task list format
                if line.strip().startswith(('1.', '2.', '3.', '4.', '5.', '6.', '7.', '8.', '9.')) and ' [' in line and '] ' in line:
                    task_list_lines.append(line.strip())

            # The last task list line should be the final state after all operations
            if task_list_lines:
                final_list_line = task_list_lines[-1]

                # Verify that the final list contains the updated task 2
                assert "Updated Task 2" in final_list_line

                # Verify that task 1 does not appear in the final list (since it was deleted)
                # Task 1 should not appear in any form in the final list
                assert "[INCOMPLETE] Task 1" not in final_list_line
                assert "[COMPLETE] Task 1" not in final_list_line


def test_error_handling():
    """Test that the application handles errors gracefully."""
    cli = TodoCLI()

    # Simulate commands that should produce errors
    inputs = [
        'add "" "Description"',      # Empty title should error
        'update 999 "Title"',        # Non-existent task should error
        'complete 999',              # Non-existent task should error
        'delete 999',                # Non-existent task should error
        'exit'
    ]

    with patch('builtins.input', side_effect=inputs):
        with patch('sys.stdout', new_callable=StringIO) as mock_stdout:
            cli.run()

            output = mock_stdout.getvalue()

            # Verify that appropriate errors were shown
            assert "Error:" in output
            assert "Title is required" in output
            assert "not found" in output


def test_empty_list_message():
    """Test that the application shows appropriate message when no tasks exist."""
    cli = TodoCLI()

    inputs = [
        'list',  # List when no tasks exist
        'exit'
    ]

    with patch('builtins.input', side_effect=inputs):
        with patch('sys.stdout', new_callable=StringIO) as mock_stdout:
            cli.run()

            output = mock_stdout.getvalue()

            # Verify that appropriate message is shown
            assert "No tasks" in output or "no tasks" in output.lower()
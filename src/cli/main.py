"""
Main console interface for the todo application.
"""
import argparse
import sys
import shlex
from typing import List
from ..services.task_service import TaskService


class TodoCLI:
    """
    Handles user input and command parsing for the todo application.
    Provides the main application loop and formats output to the user.
    """

    def __init__(self):
        """Initialize the CLI with a task service."""
        self.task_service = TaskService()
        self.parser = self._create_parser()

    def _create_parser(self) -> argparse.ArgumentParser:
        """Create and configure the argument parser."""
        parser = argparse.ArgumentParser(
            prog='todo-app',
            description='In-Memory Python Todo Console Application',
            add_help=False
        )

        # Add subparsers for different commands
        subparsers = parser.add_subparsers(dest='command', help='Available commands')

        # Add command
        add_parser = subparsers.add_parser('add', help='Add a new task')
        add_parser.add_argument('title', help='Task title')
        add_parser.add_argument('description', nargs='?', default='', help='Task description')

        # List command
        subparsers.add_parser('list', help='List all tasks')

        # Update command
        update_parser = subparsers.add_parser('update', help='Update an existing task')
        update_parser.add_argument('id', type=int, help='Task ID')
        update_parser.add_argument('title', help='New task title')
        update_parser.add_argument('description', nargs='?', default='', help='New task description')

        # Delete command
        delete_parser = subparsers.add_parser('delete', help='Delete a task')
        delete_parser.add_argument('id', type=int, help='Task ID')

        # Complete command
        complete_parser = subparsers.add_parser('complete', help='Mark task as complete')
        complete_parser.add_argument('id', type=int, help='Task ID')

        # Incomplete command
        incomplete_parser = subparsers.add_parser('incomplete', help='Mark task as incomplete')
        incomplete_parser.add_argument('id', type=int, help='Task ID')

        # Exit command
        subparsers.add_parser('exit', help='Exit the application')

        return parser

    def run(self):
        """Run the main application loop."""
        print("Welcome to the In-Memory Python Todo Console Application!")
        print("Type 'help' for available commands or 'exit' to quit.\n")

        while True:
            try:
                # Get user input
                user_input = input("> ").strip()

                if not user_input:
                    continue

                # Parse the command
                args = self._parse_command(user_input)

                if args is None:
                    continue

                # Execute the command
                result = self._execute_command(args)

                if result == "exit":
                    print("Goodbye!")
                    break

            except KeyboardInterrupt:
                print("\nGoodbye!")
                break
            except Exception as e:
                print(f"Error: {str(e)}")

    def _parse_command(self, user_input: str):
        """Parse user input into command arguments."""
        # Special case for help command
        if user_input.lower() == 'help':
            self.parser.print_help()
            return None

        # Use shlex to properly handle quoted arguments
        try:
            args = shlex.split(user_input)
        except ValueError as e:
            print(f"Error: Invalid command format - {str(e)}")
            return None

        # Special case for exit command (not handled by argparse)
        if args and args[0].lower() == 'exit':
            class ExitArgs:
                command = 'exit'
            return ExitArgs()

        try:
            # Parse the arguments
            parsed_args = self.parser.parse_args(args)
            return parsed_args
        except SystemExit:
            # argparse calls sys.exit when there's an error, we want to handle it gracefully
            return None

    def _execute_command(self, args):
        """Execute the parsed command."""
        if args.command == 'add':
            return self._handle_add(args)
        elif args.command == 'list':
            return self._handle_list(args)
        elif args.command == 'update':
            return self._handle_update(args)
        elif args.command == 'delete':
            return self._handle_delete(args)
        elif args.command == 'complete':
            return self._handle_complete(args)
        elif args.command == 'incomplete':
            return self._handle_incomplete(args)
        elif args.command == 'exit':
            return "exit"
        else:
            print(f"Unknown command: {args.command}")
            return None

    def _handle_add(self, args):
        """Handle the add command."""
        try:
            task = self.task_service.add_task(args.title, args.description)
            print(f"Task added successfully with ID: {task.id}")
        except ValueError as e:
            print(f"Error: {str(e)}")

    def _handle_list(self, args):
        """Handle the list command."""
        tasks = self.task_service.list_tasks()
        if not tasks:
            print("No tasks found.")
        else:
            for task in tasks:
                status_str = "COMPLETE" if task.status else "INCOMPLETE"
                print(f"{task.id}. [{status_str}] {task.title} - {task.description}")

    def _handle_update(self, args):
        """Handle the update command."""
        try:
            result = self.task_service.update_task(args.id, args.title, args.description)
            if result:
                print(f"Task {args.id} updated successfully")
            else:
                print(f"Error: Task with ID {args.id} not found")
        except ValueError as e:
            print(f"Error: {str(e)}")

    def _handle_delete(self, args):
        """Handle the delete command."""
        result = self.task_service.delete_task(args.id)
        if result:
            print(f"Task {args.id} deleted successfully")
        else:
            print(f"Error: Task with ID {args.id} not found")

    def _handle_complete(self, args):
        """Handle the complete command."""
        result = self.task_service.mark_complete(args.id)
        if result:
            print(f"Task {args.id} marked as complete")
        else:
            print(f"Error: Task with ID {args.id} not found")

    def _handle_incomplete(self, args):
        """Handle the incomplete command."""
        result = self.task_service.mark_incomplete(args.id)
        if result:
            print(f"Task {args.id} marked as incomplete")
        else:
            print(f"Error: Task with ID {args.id} not found")


def main():
    """Main entry point for the application."""
    cli = TodoCLI()
    cli.run()


if __name__ == "__main__":
    main()
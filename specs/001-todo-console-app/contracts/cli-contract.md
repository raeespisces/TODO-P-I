# Command-Line Interface Contract

## Overview
This document defines the command-line interface contract for the In-Memory Python Todo Console Application.

## Command Format
```
command [arguments]
```

## Commands Specification

### ADD Command
- **Syntax**: `add "title" ["description"]`
- **Purpose**: Creates a new task with the given title and optional description
- **Arguments**:
  - `title` (required): Task title (string, max 200 chars)
  - `description` (optional): Task description (string, max 1000 chars)
- **Returns**: Success message with assigned task ID
- **Errors**: 
  - If title is empty: "Error: Title is required"
  - If title exceeds 200 chars: "Error: Title too long (max 200 chars)"

### LIST Command
- **Syntax**: `list`
- **Purpose**: Displays all tasks with their ID, status, title, and description
- **Arguments**: None
- **Returns**: Formatted list of all tasks
- **Errors**: None

### UPDATE Command
- **Syntax**: `update id "title" ["description"]`
- **Purpose**: Updates an existing task with new title and optional description
- **Arguments**:
  - `id` (required): Task ID (positive integer)
  - `title` (required): New task title (string, max 200 chars)
  - `description` (optional): New task description (string, max 1000 chars)
- **Returns**: Success message
- **Errors**:
  - If task ID doesn't exist: "Error: Task not found"
  - If title is empty: "Error: Title is required"

### DELETE Command
- **Syntax**: `delete id`
- **Purpose**: Removes a task by its ID
- **Arguments**:
  - `id` (required): Task ID (positive integer)
- **Returns**: Success message
- **Errors**:
  - If task ID doesn't exist: "Error: Task not found"

### COMPLETE Command
- **Syntax**: `complete id`
- **Purpose**: Marks a task as complete
- **Arguments**:
  - `id` (required): Task ID (positive integer)
- **Returns**: Success message
- **Errors**:
  - If task ID doesn't exist: "Error: Task not found"

### INCOMPLETE Command
- **Syntax**: `incomplete id`
- **Purpose**: Marks a task as incomplete
- **Arguments**:
  - `id` (required): Task ID (positive integer)
- **Returns**: Success message
- **Errors**:
  - If task ID doesn't exist: "Error: Task not found"

### EXIT Command
- **Syntax**: `exit`
- **Purpose**: Exits the application
- **Arguments**: None
- **Returns**: Application terminates
- **Errors**: None

## Error Handling
All commands follow the same error format:
- Format: "Error: [descriptive message]"
- Errors do not terminate the application, only return to the main prompt

## Valid Task ID Range
- Task IDs are positive integers
- Automatically assigned starting from 1
- IDs are never reused after deletion
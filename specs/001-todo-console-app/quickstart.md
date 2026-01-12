# Quickstart Guide: In-Memory Python Todo Console Application

## Prerequisites
- Python 3.13 or higher
- UV package manager

## Installation
1. Clone the repository
2. Navigate to the project directory
3. Install dependencies using UV:
   ```
   uv sync
   ```

## Running the Application
```
uv run python src/cli/main.py
```

## Available Commands

### Add a new task
```
add "task title" "optional description"
```

### List all tasks
```
list
```

### Update an existing task
```
update 1 "new title" "new description"
```

### Delete a task
```
delete 1
```

### Mark task as complete
```
complete 1
```

### Mark task as incomplete
```
incomplete 1
```

### Exit the application
```
exit
```

## Example Usage
```
> add "Buy groceries" "Get milk, bread, and eggs"
Task added successfully with ID: 1

> list
1. [INCOMPLETE] Buy groceries - Get milk, bread, and eggs

> complete 1
Task 1 marked as complete

> list
1. [COMPLETE] Buy groceries - Get milk, bread, and eggs

> exit
```

## Notes
- All data is stored in memory and will be lost when the application exits
- Task IDs are automatically generated and cannot be changed
- Descriptions are optional when adding tasks
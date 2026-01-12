# Data Model: In-Memory Python Todo Console Application

## Task Entity

### Attributes
- **ID**: Integer, unique identifier, auto-generated
- **Title**: String, required, max length 200 characters
- **Description**: String, optional, max length 1000 characters
- **Status**: Boolean, default False (incomplete)

### Relationships
- No relationships with other entities (standalone entity)

### Validation Rules
- Title is required and cannot be empty
- Title must be at most 200 characters
- Description can be empty or up to 1000 characters
- Status defaults to False (incomplete) when creating a new task

### State Transitions
- Status can transition from False (incomplete) to True (complete)
- Status can transition from True (complete) to False (incomplete)

## In-Memory Storage Structure

### Data Container
- Python dictionary with integer keys (task IDs) mapping to Task objects
- Example: `{1: <Task object>, 2: <Task object>, ...}`
- Provides O(1) access time for all operations

### ID Generation
- Auto-incrementing integer starting from 1
- Uses the length of the storage dictionary + 1 for new tasks
- Ensures uniqueness of IDs
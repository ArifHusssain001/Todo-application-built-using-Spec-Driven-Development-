# Project Structure

This document describes the directory structure of the Todo CLI application.

## Directory Layout

```
.
├── src/                    # Source code directory
│   ├── __init__.py        # Package initialization
│   └── task.py            # Task model class
│
├── tests/                  # Test directory
│   ├── __init__.py        # Test package initialization
│   └── test_task.py       # Unit tests for Task model
│
├── .kiro/                  # Kiro specification files
│   └── specs/
│       └── phase1-task-crud/
│           ├── requirements.md
│           ├── design.md
│           └── tasks.md
│
└── README.md              # Project documentation
```

## Components

### Task Model (`src/task.py`)
The Task class represents a single todo item with:
- `id`: Unique integer identifier (auto-assigned)
- `title`: Task title (required, non-empty string)
- `description`: Optional task description (string or None)
- `completed`: Completion status (boolean, default False)

### Tests (`tests/`)
Unit tests for the Task model covering:
- Task initialization with and without description
- Default values (completed = False)
- String representation
- Equality comparison
- Attribute modification

## Running Tests

To run all tests:
```bash
python -m pytest tests/ -v
```

To run specific test file:
```bash
python -m pytest tests/test_task.py -v
```

## Next Steps

The following components will be implemented in subsequent tasks:
- TaskManager class (task CRUD operations)
- UserInterface class (CLI menu and interaction)
- Main entry point (application startup)

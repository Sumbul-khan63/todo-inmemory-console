# Todo Console Application

A simple in-memory todo application built with Python 3.13+.

## Features

1. Add tasks with title and description
2. List all tasks with their status
3. Update task title and description by ID
4. Delete tasks by ID
5. Mark tasks as complete/incomplete

## Project Structure

```
todo-app/
├── specs/
│   └── todo_basic_spec.md
├── src/
│   ├── task.py          # Task class definition
│   ├── todo_manager.py  # TodoManager class with in-memory storage
│   ├── main.py          # Console application entry point
│   └── test_app.py      # Test script
├── README.md
├── CLAUDE.md
└── constitution.md
```

## How to Run

To run the application:

```bash
cd src
python main.py
```

## Usage

The application provides a menu-driven interface:

- Option 1: Add a new task
- Option 2: List all tasks
- Option 3: Update an existing task
- Option 4: Delete a task
- Option 5: Mark a task as complete
- Option 6: Mark a task as incomplete
- Option 7: Exit the application

## Technical Details

- All tasks are stored in memory (no persistent storage)
- Tasks have ID, title, description, and completion status
- The application uses a modular design with separate classes for Task and TodoManager
# Todo Console App – Basic Specification (Phase I)

## Overview
This specification defines the basic functionality for an in-memory Todo console application.

## Data Model
A Todo item consists of:
- id (integer, auto-incremented)
- title (string)
- description (string)
- completed (boolean)

## Functional Requirements

### 1. Add Task
- User can add a new task by providing a title and description.
- Each task is assigned a unique ID.

### 2. View Tasks
- User can view a list of all tasks.
- Each task displays:
  - ID
  - Title
  - Description
  - Completion status

### 3. Update Task
- User can update the title or description of an existing task using its ID.

### 4. Delete Task
- User can delete a task using its ID.

### 5. Mark Task Complete / Incomplete
- User can toggle the completion status of a task.

## Constraints
- All data must remain in memory.
- No external database or file storage is allowed.
- Application runs entirely in the terminal.

## Acceptance Criteria
- All five features must function correctly.
- Application must not crash on invalid input.

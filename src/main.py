"""
Main console application for the Todo App
"""
from todo_manager import TodoManager
from task import Task
from typing import Optional


def display_menu():
    """
    Display the main menu options
    """
    print("\n" + "="*40)
    print("TODO CONSOLE APPLICATION")
    print("="*40)
    print("1. Add Task")
    print("2. List Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Mark Task Complete")
    print("6. Mark Task Incomplete")
    print("7. Exit")
    print("-"*40)


def get_user_choice() -> int:
    """
    Get and validate user's menu choice
    """
    while True:
        try:
            choice = int(input("Enter your choice (1-7): "))
            if 1 <= choice <= 7:
                return choice
            else:
                print("Please enter a number between 1 and 7.")
        except ValueError:
            print("Please enter a valid number.")


def add_task_ui(manager: TodoManager):
    """
    Handle adding a new task via UI
    """
    print("\n--- Add New Task ---")
    title = input("Enter task title: ").strip()
    if not title:
        print("Task title cannot be empty!")
        return
    
    description = input("Enter task description (optional): ").strip()
    
    task = manager.add_task(title, description)
    print(f"Task added successfully with ID: {task.id}")


def list_tasks_ui(manager: TodoManager):
    """
    Display all tasks
    """
    print("\n--- All Tasks ---")
    tasks = manager.get_all_tasks()
    
    if not tasks:
        print("No tasks found.")
        return
    
    for task in tasks:
        status = "✓" if task.completed else "○"
        print(f"[{status}] {task.id}. {task.title} - {task.description}")


def update_task_ui(manager: TodoManager):
    """
    Handle updating a task via UI
    """
    print("\n--- Update Task ---")
    try:
        task_id = int(input("Enter task ID to update: "))
    except ValueError:
        print("Invalid task ID. Please enter a number.")
        return
    
    task = manager.get_task_by_id(task_id)
    if not task:
        print(f"Task with ID {task_id} not found.")
        return
    
    print(f"Current task: {task}")
    
    new_title = input(f"Enter new title (current: '{task.title}', press Enter to keep current): ").strip()
    new_description = input(f"Enter new description (current: '{task.description}', press Enter to keep current): ").strip()
    
    # Use None if user didn't enter anything to keep the original value
    title = new_title if new_title else None
    description = new_description if new_description else None
    
    if title is None and description == "":
        # Special case: if user entered an empty string for description, we want to update it to empty
        description = "" if new_description == "" else None
    
    if description == "":
        # If the user wants to clear the description
        updated = manager.update_task(task_id, title, description)
    else:
        # Only update if there's something to update
        title = new_title if new_title else task.title
        description = new_description if new_description else task.description
        updated = manager.update_task(task_id, title, description)
    
    if updated:
        print("Task updated successfully.")
    else:
        print("Failed to update task.")


def delete_task_ui(manager: TodoManager):
    """
    Handle deleting a task via UI
    """
    print("\n--- Delete Task ---")
    try:
        task_id = int(input("Enter task ID to delete: "))
    except ValueError:
        print("Invalid task ID. Please enter a number.")
        return
    
    task = manager.get_task_by_id(task_id)
    if not task:
        print(f"Task with ID {task_id} not found.")
        return
    
    confirm = input(f"Are you sure you want to delete task '{task.title}'? (y/N): ").lower()
    if confirm == 'y':
        if manager.delete_task(task_id):
            print("Task deleted successfully.")
        else:
            print("Failed to delete task.")
    else:
        print("Deletion cancelled.")


def mark_task_complete_ui(manager: TodoManager):
    """
    Handle marking a task as complete via UI
    """
    print("\n--- Mark Task Complete ---")
    try:
        task_id = int(input("Enter task ID to mark complete: "))
    except ValueError:
        print("Invalid task ID. Please enter a number.")
        return
    
    task = manager.get_task_by_id(task_id)
    if not task:
        print(f"Task with ID {task_id} not found.")
        return
    
    if manager.mark_task_complete(task_id):
        print(f"Task '{task.title}' marked as complete.")
    else:
        print("Failed to mark task as complete.")


def mark_task_incomplete_ui(manager: TodoManager):
    """
    Handle marking a task as incomplete via UI
    """
    print("\n--- Mark Task Incomplete ---")
    try:
        task_id = int(input("Enter task ID to mark incomplete: "))
    except ValueError:
        print("Invalid task ID. Please enter a number.")
        return
    
    task = manager.get_task_by_id(task_id)
    if not task:
        print(f"Task with ID {task_id} not found.")
        return
    
    if manager.mark_task_incomplete(task_id):
        print(f"Task '{task.title}' marked as incomplete.")
    else:
        print("Failed to mark task as incomplete.")


def main():
    """
    Main application loop
    """
    manager = TodoManager()
    
    print("Welcome to the Todo Console Application!")
    
    while True:
        display_menu()
        choice = get_user_choice()
        
        if choice == 1:
            add_task_ui(manager)
        elif choice == 2:
            list_tasks_ui(manager)
        elif choice == 3:
            update_task_ui(manager)
        elif choice == 4:
            delete_task_ui(manager)
        elif choice == 5:
            mark_task_complete_ui(manager)
        elif choice == 6:
            mark_task_incomplete_ui(manager)
        elif choice == 7:
            print("\nThank you for using the Todo Console Application!")
            break


if __name__ == "__main__":
    main()
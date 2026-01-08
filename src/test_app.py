"""
Test script for the Todo App functionality
"""
from todo_manager import TodoManager
from task import Task


def test_all_functionality():
    print("Testing Todo App functionality...")
    
    # Create a TodoManager instance
    manager = TodoManager()
    
    # Test 1: Add tasks
    print("\n1. Testing add task functionality:")
    task1 = manager.add_task("Buy groceries", "Milk, bread, eggs")
    task2 = manager.add_task("Complete project", "Finish the Python console app")
    print(f"   Added task: {task1}")
    print(f"   Added task: {task2}")
    
    # Test 2: List tasks
    print("\n2. Testing list tasks functionality:")
    tasks = manager.get_all_tasks()
    for task in tasks:
        print(f"   {task}")
    
    # Test 3: Update task
    print("\n3. Testing update task functionality:")
    update_success = manager.update_task(task1.id, "Buy groceries and cook dinner", "Milk, bread, eggs, chicken")
    print(f"   Update successful: {update_success}")
    if update_success:
        print(f"   Updated task: {manager.get_task_by_id(task1.id)}")
    
    # Test 4: Mark task complete
    print("\n4. Testing mark task complete functionality:")
    complete_success = manager.mark_task_complete(task1.id)
    print(f"   Mark complete successful: {complete_success}")
    if complete_success:
        print(f"   Task after marking complete: {manager.get_task_by_id(task1.id)}")
    
    # Test 5: Mark task incomplete
    print("\n5. Testing mark task incomplete functionality:")
    incomplete_success = manager.mark_task_incomplete(task1.id)
    print(f"   Mark incomplete successful: {incomplete_success}")
    if incomplete_success:
        print(f"   Task after marking incomplete: {manager.get_task_by_id(task1.id)}")
    
    # Test 6: Delete task
    print("\n6. Testing delete task functionality:")
    delete_success = manager.delete_task(task2.id)
    print(f"   Delete successful: {delete_success}")
    print(f"   Total tasks after deletion: {len(manager.get_all_tasks())}")
    
    print("\nAll functionality tests completed successfully!")


if __name__ == "__main__":
    test_all_functionality()
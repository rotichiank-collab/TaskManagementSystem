from task_manager import (
    add_task, 
    mark_task_as_complete, 
    view_pending_tasks, 
    calculate_progress,
    get_tasks,
    view_all_tasks
)


def display_menu():
    print("\n" + "="*50)
    print("     TASK MANAGEMENT SYSTEM")
    print("="*50)
    print("1. Add Task")
    print("2. Mark Task as Complete")
    print("3. View Pending Tasks")
    print("4. View All Tasks")
    print("5. View Progress")
    print("6. Exit")
    print("="*50)


def add_task_menu():
    try:
        print("\n--- Add New Task ---")
        title = input("Enter task title: ")
        description = input("Enter task description: ")
        due_date = input("Enter due date (YYYY-MM-DD): ")
        
        if add_task(title, description, due_date):
            print("✓ Task added successfully!")
    except ValueError as e:
        print(f"✗ Error: {str(e)}")
    except Exception as e:
        print(f"✗ Unexpected error: {str(e)}")


def mark_complete_menu():
    try:
        pending_tasks = get_tasks()
        
        if not pending_tasks:
            print("No tasks available.")
            return
        
        pending = [task for task in pending_tasks if not task["completed"]]
        
        if not pending:
            print("No pending tasks to mark as complete.")
            return
        
        print("\n--- Mark Task as Complete ---")
        print("\n" + "="*80)
        print(f"{'Index':<6} {'Title':<20} {'Description':<30} {'Due Date':<12}")
        print("="*80)
        
        for idx, task in enumerate(pending):
            print(f"{idx:<6} {task['title']:<20} {task['description']:<30} {task['due_date']:<12}")
        
        print("="*80)
        
        index = int(input("Enter task index to mark as complete: "))
        
        actual_index = pending_tasks.index(pending[index])
        
        if mark_task_as_complete(actual_index):
            print("✓ Task marked as complete!")
            
    except ValueError as e:
        if "invalid literal for int" in str(e):
            print("✗ Error: Please enter a valid number.")
        else:
            print(f"✗ Error: {str(e)}")
    except IndexError:
        print("✗ Error: Invalid task index.")
    except Exception as e:
        print(f"✗ Unexpected error: {str(e)}")


def view_progress_menu():
    try:
        progress = calculate_progress()
        
        if progress["total_tasks"] == 0:
            print("\nNo tasks yet. Add some tasks to track progress.")
            return
        
        print("\n" + "="*50)
        print("     PROGRESS STATISTICS")
        print("="*50)
        print(f"Total Tasks:              {progress['total_tasks']}")
        print(f"Completed Tasks:          {progress['completed_tasks']}")
        print(f"Pending Tasks:            {progress['pending_tasks']}")
        print(f"Completion Percentage:    {progress['completion_percentage']}%")
        print("="*50 + "\n")
        
    except Exception as e:
        print(f"✗ Error: {str(e)}")


def main():
    print("\n" + "="*50)
    print("  Welcome to Task Management System!")
    print("="*50)
    
    while True:
        display_menu()
        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            add_task_menu()
        elif choice == "2":
            mark_complete_menu()
        elif choice == "3":
            print("\n--- Pending Tasks ---")
            view_pending_tasks()
        elif choice == "4":
            print("\n--- All Tasks ---")
            view_all_tasks()
        elif choice == "5":
            view_progress_menu()
        elif choice == "6":
            print("\n✓ Thank you for using Task Management System. Goodbye!")
            break
        else:
            print("✗ Invalid choice. Please enter a number between 1-6.")
        

if __name__ == "__main__":
    main()

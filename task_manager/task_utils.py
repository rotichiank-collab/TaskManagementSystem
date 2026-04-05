from datetime import datetime
from .validation import validate_task_title, validate_task_description, validate_due_date


tasks = []


def add_task(title, description, due_date):
    try:
        validate_task_title(title)
        validate_task_description(description)
        validate_due_date(due_date)
        
        task = {
            "title": title.strip(),
            "description": description.strip(),
            "due_date": due_date,
            "completed": False,
            "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        
        tasks.append(task)
        return True
        
    except ValueError as e:
        raise ValueError(f"Failed to add task: {str(e)}")


def mark_task_as_complete(index):
    try:
        if index < 0 or index >= len(tasks):
            raise IndexError("Task index out of range.")
        
        tasks[index]["completed"] = True
        return True
        
    except IndexError as e:
        raise IndexError(f"Failed to mark task: {str(e)}")


def view_pending_tasks():
    pending = [task for task in tasks if not task["completed"]]
    
    if not pending:
        print("No pending tasks.")
        return pending
    
    print("\n" + "="*80)
    print(f"{'Index':<6} {'Title':<20} {'Description':<30} {'Due Date':<12} {'Status':<10}")
    print("="*80)
    
    for idx, task in enumerate(pending):
        status = "Pending"
        print(f"{idx:<6} {task['title']:<20} {task['description']:<30} {task['due_date']:<12} {status:<10}")
    
    print("="*80 + "\n")
    return pending


def view_all_tasks():
    if not tasks:
        print("No tasks available.")
        return tasks
    
    print("\n" + "="*80)
    print(f"{'Index':<6} {'Title':<20} {'Description':<30} {'Due Date':<12} {'Status':<10}")
    print("="*80)
    
    for idx, task in enumerate(tasks):
        status = "Completed" if task["completed"] else "Pending"
        print(f"{idx:<6} {task['title']:<20} {task['description']:<30} {task['due_date']:<12} {status:<10}")
    
    print("="*80 + "\n")
    return tasks


def calculate_progress():
    if not tasks:
        return {
            "total_tasks": 0,
            "completed_tasks": 0,
            "pending_tasks": 0,
            "completion_percentage": 0.0
        }
    
    completed = sum(1 for task in tasks if task["completed"])
    total = len(tasks)
    percentage = (completed / total) * 100
    
    progress = {
        "total_tasks": total,
        "completed_tasks": completed,
        "pending_tasks": total - completed,
        "completion_percentage": round(percentage, 2)
    }
    
    return progress


def get_tasks():
    return tasks

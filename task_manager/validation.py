from datetime import datetime


def validate_task_title(title):
    if not isinstance(title, str):
        raise ValueError("Title must be a string.")
    
    if len(title.strip()) == 0:
        raise ValueError("Title cannot be empty.")
    
    if len(title) > 100:
        raise ValueError("Title cannot exceed 100 characters.")
    
    return True


def validate_task_description(description):
    if not isinstance(description, str):
        raise ValueError("Description must be a string.")
    
    if len(description.strip()) == 0:
        raise ValueError("Description cannot be empty.")
    
    if len(description) > 500:
        raise ValueError("Description cannot exceed 500 characters.")
    
    return True


def validate_due_date(due_date):
    if not isinstance(due_date, str):
        raise ValueError("Due date must be a string.")
    
    try:
        date_obj = datetime.strptime(due_date, "%Y-%m-%d")
        if date_obj.date() < datetime.now().date():
            raise ValueError("Due date cannot be in the past.")
        return True
    except ValueError as e:
        if "does not match format" in str(e):
            raise ValueError("Due date must be in 'YYYY-MM-DD' format.")
        raise

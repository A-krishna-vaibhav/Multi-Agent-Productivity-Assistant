from database.db import save_task, get_tasks
from datetime import datetime

def create_task(title: str, priority: str = "medium", due_date: str = None):
    task = {
        "title": title,
        "priority": priority,
        "due_date": due_date,
        "status": "pending",
        "created_at": datetime.now().isoformat()
    }
    save_task(task)
    return {"status": "created", "task": task}

def list_tasks():
    return get_tasks()

TASK_TOOLS = [
    {
        "name": "create_task",
        "description": "Create a new task with title, priority and due date",
        "parameters": {
            "type": "object",
            "properties": {
                "title": {"type": "string"},
                "priority": {"type": "string", "enum": ["low", "medium", "high"]},
                "due_date": {"type": "string"}
            },
            "required": ["title"]
        }
    },
    {
        "name": "list_tasks",
        "description": "Get all existing tasks",
        "parameters": {"type": "object", "properties": {}}
    }
]
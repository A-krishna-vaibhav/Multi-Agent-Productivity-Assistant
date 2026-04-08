from google import genai
from google.genai import types
from database.db import save_task, get_tasks
import os, json
from datetime import datetime

def run_task_agent(user_message: str) -> str:
    try:
        client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
        tasks = get_tasks()
        context = f"Existing tasks: {json.dumps(tasks)}\nUser request: {user_message}"
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=context,
            config=types.GenerateContentConfig(
                system_instruction="You are a task management assistant. Extract task details and respond with a JSON object with fields: action (create/list), title, priority (low/medium/high), due_date. For list requests just return {\"action\": \"list\"}."
            )
        )
        text = response.text.strip().replace("```json", "").replace("```", "").strip()
        try:
            data = json.loads(text)
            if data.get("action") == "create":
                task = {
                    "title": data.get("title", "New Task"),
                    "priority": data.get("priority", "medium"),
                    "due_date": data.get("due_date", ""),
                    "status": "pending",
                    "created_at": datetime.now().isoformat()
                }
                save_task(task)
                return f"Task created: {task['title']} (Priority: {task['priority']})"
            elif data.get("action") == "list":
                tasks = get_tasks()
                if not tasks:
                    return "No tasks found."
                return "Your tasks:\n" + "\n".join([f"- {t.get('title')} [{t.get('priority')}]" for t in tasks])
        except Exception as parse_err:
            return f"Task agent parse error: {str(parse_err)}\nRaw: {response.text}"
        return response.text
    except Exception as e:
        return f"Task agent error: {str(e)}"

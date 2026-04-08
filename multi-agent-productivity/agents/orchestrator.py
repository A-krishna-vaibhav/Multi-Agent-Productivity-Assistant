from google import genai
from google.genai import types
from agents.task_agent import run_task_agent
from agents.calendar_agent import run_calendar_agent
from agents.notes_agent import run_notes_agent
import os

def orchestrate(user_message: str) -> str:
    try:
        client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=user_message,
            config=types.GenerateContentConfig(
                system_instruction="You are a router. Based on the user message, reply with ONLY one word: task_agent, calendar_agent, or notes_agent. Tasks/todos → task_agent. Meetings/events/schedule → calendar_agent. Notes/reminders/ideas → notes_agent."
            )
        )
        route = response.text.strip().lower()
    except Exception as e:
        return f"Routing error: {str(e)}"

    if "task" in route:
        return run_task_agent(user_message)
    elif "calendar" in route:
        return run_calendar_agent(user_message)
    elif "notes" in route:
        return run_notes_agent(user_message)
    else:
        return run_task_agent(user_message)

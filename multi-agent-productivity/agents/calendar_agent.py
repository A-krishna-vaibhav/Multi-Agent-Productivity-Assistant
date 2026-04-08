from google import genai
from google.genai import types
from database.db import save_event, get_events
import os, json
from datetime import datetime

def run_calendar_agent(user_message: str) -> str:
    try:
        client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
        events = get_events()
        context = f"Existing events: {json.dumps(events)}\nUser request: {user_message}"
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=context,
            config=types.GenerateContentConfig(
                system_instruction="You are a calendar assistant. Extract event details and respond with JSON: action (create/list), title, date, time, description. For list requests return {\"action\": \"list\"}."
            )
        )
        text = response.text.strip().replace("```json", "").replace("```", "").strip()
        try:
            data = json.loads(text)
            if data.get("action") == "create":
                event = {
                    "title": data.get("title", "New Event"),
                    "date": data.get("date", ""),
                    "time": data.get("time", ""),
                    "description": data.get("description", ""),
                    "created_at": datetime.now().isoformat()
                }
                save_event(event)
                return f"Event scheduled: {event['title']} on {event['date']} at {event['time']}"
            elif data.get("action") == "list":
                events = get_events()
                if not events:
                    return "No events scheduled."
                return "Your events:\n" + "\n".join([f"- {e.get('title')} on {e.get('date')} at {e.get('time')}" for e in events])
        except Exception as parse_err:
            return f"Calendar agent parse error: {str(parse_err)}\nRaw: {response.text}"
        return response.text
    except Exception as e:
        return f"Calendar agent error: {str(e)}"

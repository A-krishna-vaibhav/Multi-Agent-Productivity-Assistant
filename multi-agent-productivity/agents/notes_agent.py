from google import genai
from google.genai import types
from database.db import save_note, get_notes
import os, json
from datetime import datetime

def run_notes_agent(user_message: str) -> str:
    try:
        client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
        notes = get_notes()
        context = f"Existing notes: {json.dumps(notes)}\nUser request: {user_message}"
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=context,
            config=types.GenerateContentConfig(
                system_instruction="You are a notes assistant. Respond with JSON: action (create/list/search), title, content, tags. For list return {\"action\": \"list\"}."
            )
        )
        text = response.text.strip().replace("```json", "").replace("```", "").strip()
        try:
            data = json.loads(text)
            if data.get("action") == "create":
                note = {
                    "title": data.get("title", "Note"),
                    "content": data.get("content", ""),
                    "tags": data.get("tags", []),
                    "created_at": datetime.now().isoformat()
                }
                save_note(note)
                return f"Note saved: {note['title']}"
            elif data.get("action") == "list":
                notes = get_notes()
                if not notes:
                    return "No notes found."
                return "Your notes:\n" + "\n".join([f"- {n.get('title')}: {n.get('content','')[:60]}" for n in notes])
        except Exception as parse_err:
            return f"Notes agent parse error: {str(parse_err)}\nRaw: {response.text}"
        return response.text
    except Exception as e:
        return f"Notes agent error: {str(e)}"

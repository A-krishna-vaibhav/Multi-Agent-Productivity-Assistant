import os
from google.cloud import firestore

db = firestore.Client(
    project=os.getenv("GOOGLE_CLOUD_PROJECT", "multi-agent-assistant-492509"),
    database="default"
)

def save_task(task): db.collection("tasks").add(task)
def get_tasks(): return [d.to_dict() for d in db.collection("tasks").stream()]
def save_event(event): db.collection("events").add(event)
def get_events(): return [d.to_dict() for d in db.collection("events").stream()]
def save_note(note): db.collection("notes").add(note)
def get_notes(): return [d.to_dict() for d in db.collection("notes").stream()]

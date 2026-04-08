# ARIA — User Guide
### Multi-Agent Productivity Assistant

---

## What is ARIA?

ARIA is a conversational AI assistant that helps you manage your **tasks**, **calendar events**, and **notes** — all through plain English chat. You don't need to learn any commands or navigate menus. Just type naturally and ARIA figures out what to do.

---

## Getting Started

Open ARIA in your browser:
```
https://multi-agent-assistant-459014731430.us-central1.run.app
```

When the page loads:
- The top-right corner shows **● CONNECTED** in green — this means ARIA is ready
- If it shows **offline**, wait a few seconds and refresh

---

## How to Use ARIA

### Sending a Message
Type your request in the message box at the bottom and press **Enter** (or click the → button).

To add a new line without sending, press **Shift + Enter**.

### Quick Commands
Click any item in the left sidebar under **Quick Commands** to instantly send a pre-written request:

| Quick Command | What it does |
|---|---|
| New high-priority task | Creates an urgent task |
| Schedule meeting | Schedules a calendar event |
| View all tasks | Lists everything on your task list |
| Upcoming events | Shows all scheduled events |
| Save a note | Creates a new note |
| View all notes | Lists all your saved notes |

---

## Task Management

ARIA's **Task Manager** agent handles anything to do with to-dos and tasks.

### Creating a Task
```
Add a task: review the project proposal
Add a task: submit report by Friday, high priority
Create a task: call the client — urgent
```

### Viewing Tasks
```
Show all my tasks
List my tasks
What do I need to do?
```

### What gets saved
Each task stores:
- **Title** — what the task is
- **Priority** — low / medium / high
- **Due date** — if you mention one
- **Status** — starts as `pending`

---

## Calendar & Events

ARIA's **Calendar** agent handles meetings, events, and scheduling.

### Scheduling an Event
```
Schedule a team standup tomorrow at 9am
Book a meeting with the design team on Friday at 2pm
Add an event: product demo on April 15 at 3pm
```

### Viewing Events
```
Show my upcoming events
What's on my calendar?
List all scheduled meetings
```

### What gets saved
Each event stores:
- **Title** — name of the event
- **Date** — when it occurs
- **Time** — what time
- **Description** — optional details

---

## Notes

ARIA's **Notes** agent saves ideas, reminders, and freeform text.

### Saving a Note
```
Save a note: key ideas for the Q3 roadmap
Note: the client prefers weekly check-ins
Remember: update the README before deployment
```

### Viewing Notes
```
Show all my notes
What notes do I have?
List my notes
```

### What gets saved
Each note stores:
- **Title** — auto-generated from your input
- **Content** — the full note text
- **Tags** — auto-detected keywords

---

## Themes

ARIA supports **dark mode** and **light mode**.

Click the **moon/sun icon** (🌙 / ☀️) in the top-right corner to switch. Your preference is saved automatically and remembered next time you open the app.

---

## Understanding the Agent Indicators

The left sidebar shows which AI agent is currently active:

| Agent | Colour | Handles |
|---|---|---|
| Task Manager | Amber/Gold | Tasks, to-dos, priorities |
| Calendar | Rose/Pink | Events, meetings, scheduling |
| Notes | Teal | Notes, ideas, reminders |

When ARIA is processing your message, the relevant agent lights up as **active**, then returns to **idle**.

---

## Tips for Best Results

- **Be specific with dates**: Say "tomorrow at 10am" or "April 20 at 3pm" rather than "soon"
- **Mention priority**: Say "high priority" or "urgent" for important tasks
- **One request at a time**: ARIA handles one action per message best
- **Natural language works**: You don't need rigid formatting — just write as you'd speak

---

## Example Conversation

```
You:   Add a task: finish hackathon demo by tonight, high priority
ARIA:  Task created: finish hackathon demo by tonight (Priority: high)

You:   Schedule team review meeting tomorrow at 11am
ARIA:  Event scheduled: team review meeting on 2026-04-09 at 11:00

You:   Save a note: remember to add error handling to the API
ARIA:  Note saved: remember to add error handling to the API

You:   Show all my tasks
ARIA:  Your tasks:
       - finish hackathon demo by tonight [high]
```

---

## Troubleshooting

| Problem | Solution |
|---|---|
| Shows "offline" | Refresh the page; the server may be waking up (cold start ~10s) |
| "Could not reach the server" | Check your internet connection and try again |
| Response seems wrong | Rephrase your request more clearly |
| Tasks/notes not saving | The status dot should be green; if offline, wait and retry |

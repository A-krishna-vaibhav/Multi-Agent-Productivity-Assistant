# ARIA — Developer Documentation
### Multi-Agent Productivity Assistant — Technical Reference

---

## Project Overview

ARIA is a multi-agent AI productivity assistant built with:
- **Frontend**: Vanilla HTML/CSS/JS (single file `index.html`)
- **Backend**: FastAPI (Python 3.11)
- **AI**: Google Gemini 2.5 Flash via `google-genai` SDK
- **Database**: Google Cloud Firestore (Native mode)
- **Deployment**: Google Cloud Run

---

## Repository Structure

```
multi-agent-productivity/
│
├── main.py                   # FastAPI app entry point
├── index.html                # Frontend UI (served by FastAPI)
├── requirements.txt          # Python dependencies
├── Dockerfile                # Container definition
├── .env                      # Local environment variables (DO NOT COMMIT)
│
├── agents/
│   ├── __init__.py
│   ├── orchestrator.py       # Routes messages to the correct agent
│   ├── task_agent.py         # Manages tasks/to-dos
│   ├── calendar_agent.py     # Manages events/meetings
│   └── notes_agent.py        # Manages notes/ideas
│
├── database/
│   ├── __init__.py
│   └── db.py                 # Firestore read/write helpers
│
└── tools/                    # Reserved for future tool schemas
    ├── __init__.py
    ├── task_tools.py
    ├── calendar_tools.py
    └── notes_tools.py
```

---

## Architecture

```
Browser (index.html)
        │
        │  POST /chat  { message: "..." }
        ▼
   FastAPI (main.py)
        │
        ▼
  Orchestrator (orchestrator.py)
        │  Calls Gemini 2.5 Flash with routing prompt
        │  Returns: "task_agent" | "calendar_agent" | "notes_agent"
        │
        ├──► Task Agent (task_agent.py)
        │         │  Calls Gemini with task context + user message
        │         │  Parses JSON → saves/reads from Firestore
        │
        ├──► Calendar Agent (calendar_agent.py)
        │         │  Calls Gemini with events context + user message
        │         │  Parses JSON → saves/reads from Firestore
        │
        └──► Notes Agent (notes_agent.py)
                  │  Calls Gemini with notes context + user message
                  │  Parses JSON → saves/reads from Firestore
```

---

## Local Development Setup

### Prerequisites
- Python 3.11+
- Google Cloud SDK (`gcloud`)
- A Google Cloud project with Firestore (Native mode) enabled
- A Gemini API key from [Google AI Studio](https://aistudio.google.com)

### Steps

```bash
# 1. Clone / navigate to project
cd multi-agent-productivity

# 2. Create virtual environment
python -m venv venv
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Set up environment variables
cp .env.example .env
# Edit .env and fill in your values

# 5. Authenticate with Google Cloud (for Firestore)
gcloud auth application-default login

# 6. Run the server
uvicorn main:app --reload --port 8080

# 7. Open in browser
open http://localhost:8080
```

---

## Environment Variables

| Variable | Required | Description |
|---|---|---|
| `GEMINI_API_KEY` | ✅ | API key from Google AI Studio |
| `GOOGLE_CLOUD_PROJECT` | ✅ | GCP project ID (e.g. `multi-agent-assistant-492509`) |

Create a `.env` file in the project root:
```
GEMINI_API_KEY=your_key_here
GOOGLE_CLOUD_PROJECT=your_project_id_here
```

> ⚠️ **Never commit `.env` to version control.** Add it to `.gitignore`.

---

## API Reference

### `GET /`
Returns the frontend `index.html`.

### `GET /health`
Health check endpoint. Returns `{"status": "ok"}`.

Used by the frontend to show the green **CONNECTED** dot.

### `POST /chat`
Main endpoint. Accepts a message and returns an AI response.

**Request body:**
```json
{
  "message": "Add a task: finish the demo"
}
```

**Response:**
```json
{
  "response": "Task created: finish the demo (Priority: medium)"
}
```

**Error response (HTTP 200 with error text):**
```json
{
  "response": "Task agent error: 403 ..."
}
```

---

## Module Reference

### `main.py`

```python
app = FastAPI(title="Multi-Agent Productivity Assistant")
```

- Adds `CORSMiddleware` with `allow_origins=["*"]`
- Serves `index.html` at `GET /`
- Calls `orchestrate(req.message)` on `POST /chat`

---

### `agents/orchestrator.py`

**Function:** `orchestrate(user_message: str) -> str`

Calls Gemini 2.5 Flash with a single-word routing prompt. Routes to:
- `task_agent` — if response contains `"task"`
- `calendar_agent` — if response contains `"calendar"`
- `notes_agent` — if response contains `"notes"`
- Falls back to `task_agent` if routing is ambiguous

**System prompt used:**
> "You are a router. Based on the user message, reply with ONLY one word: task_agent, calendar_agent, or notes_agent."

---

### `agents/task_agent.py`

**Function:** `run_task_agent(user_message: str) -> str`

1. Fetches existing tasks from Firestore
2. Sends context + user message to Gemini
3. Parses JSON response with fields: `action`, `title`, `priority`, `due_date`
4. On `action = "create"`: saves task to Firestore, returns confirmation
5. On `action = "list"`: returns formatted task list

**Firestore document schema:**
```json
{
  "title": "string",
  "priority": "low | medium | high",
  "due_date": "string",
  "status": "pending",
  "created_at": "ISO 8601 datetime"
}
```

---

### `agents/calendar_agent.py`

**Function:** `run_calendar_agent(user_message: str) -> str`

1. Fetches existing events from Firestore
2. Sends context + user message to Gemini
3. Parses JSON response with fields: `action`, `title`, `date`, `time`, `description`
4. On `action = "create"`: saves event to Firestore, returns confirmation
5. On `action = "list"`: returns formatted events list

**Firestore document schema:**
```json
{
  "title": "string",
  "date": "string",
  "time": "string",
  "description": "string",
  "created_at": "ISO 8601 datetime"
}
```

---

### `agents/notes_agent.py`

**Function:** `run_notes_agent(user_message: str) -> str`

1. Fetches existing notes from Firestore
2. Sends context + user message to Gemini
3. Parses JSON response with fields: `action`, `title`, `content`, `tags`
4. On `action = "create"`: saves note to Firestore, returns confirmation
5. On `action = "list"`: returns formatted notes list (content truncated to 60 chars)

**Firestore document schema:**
```json
{
  "title": "string",
  "content": "string",
  "tags": ["string"],
  "created_at": "ISO 8601 datetime"
}
```

---

### `database/db.py`

Thin wrapper over `google.cloud.firestore.Client()`.

| Function | Collection | Description |
|---|---|---|
| `save_task(task: dict)` | `tasks` | Adds a new task document |
| `get_tasks() -> list` | `tasks` | Returns all task documents |
| `save_event(event: dict)` | `events` | Adds a new event document |
| `get_events() -> list` | `events` | Returns all event documents |
| `save_note(note: dict)` | `notes` | Adds a new note document |
| `get_notes() -> list` | `notes` | Returns all note documents |

---

## Deployment — Google Cloud Run

### First-time deploy
```bash
gcloud run deploy multi-agent-assistant \
  --source . \
  --region=us-central1 \
  --allow-unauthenticated \
  --set-env-vars GEMINI_API_KEY=<your_key>,GOOGLE_CLOUD_PROJECT=multi-agent-assistant-492509
```

### Redeploy after code changes
```bash
# From inside multi-agent-productivity/
gcloud run deploy multi-agent-assistant \
  --source . \
  --region=us-central1 \
  --allow-unauthenticated \
  --set-env-vars GEMINI_API_KEY=<your_key>,GOOGLE_CLOUD_PROJECT=multi-agent-assistant-492509
```

### View live logs
```bash
gcloud run services logs read multi-agent-assistant \
  --region=us-central1 --limit=50
```

### Service URL
```
https://multi-agent-assistant-459014731430.us-central1.run.app
```

---

## Dockerfile

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8080"]
```

Cloud Run expects the app to listen on port **8080**.

---

## Dependencies (`requirements.txt`)

| Package | Purpose |
|---|---|
| `fastapi` | Web framework |
| `uvicorn[standard]` | ASGI server |
| `google-genai` | Gemini AI SDK |
| `google-cloud-firestore` | Firestore database client |
| `python-dotenv` | Load `.env` file locally |
| `pydantic` | Request/response validation |

---

## Frontend (`index.html`)

Single-file vanilla JS app. Key variables:

```js
var apiUrl = 'https://multi-agent-assistant-459014731430.us-central1.run.app';
```

To point to a different backend, update this variable.

### Theme System
- Stored in `localStorage` under key `ariaTheme`
- Values: `"dark"` or `"light"`
- Applied via `data-theme` attribute on `<html>`
- Auto-detects `prefers-color-scheme` on first load

### CSS Variables (Dark mode defaults)
```css
--bg: #0f0608
--accent: #c0364f
--font-display: 'Playfair Display'
--font-body: 'Libre Baskerville'
--font-mono: 'IBM Plex Mono'
```

---

## Known Limitations & Future Improvements

| Issue | Recommendation |
|---|---|
| No user isolation — all users share one Firestore collection | Add `session_id` to every document and filter by it |
| No ordering on Firestore reads | Add `.order_by('created_at').limit(50)` to all `get_*` functions |
| `genai.Client()` instantiated on every request | Move to module-level singleton for performance |
| `tools/` directory is unused scaffolding | Implement function calling schemas or delete |
| `.env` not in `.gitignore` | Add `.env` to `.gitignore` immediately |
| No task update/delete | Add `action: "update"` and `action: "delete"` handling in agents |
| No authentication | Add Firebase Auth or Google OAuth for multi-user support |

---

## GCP Services Used

| Service | Purpose |
|---|---|
| Cloud Run | Hosts the FastAPI container |
| Cloud Firestore | Stores tasks, events, notes |
| Cloud Build | Builds the container on deploy |
| Artifact Registry | Stores built container images |
| Google AI (Gemini) | Powers all 4 AI agents |

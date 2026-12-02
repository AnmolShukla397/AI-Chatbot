# Programming Helper Chatbot

**An early experiment in streaming a local language model through a web interface.**

This project uses FastAPI and Ollama to answer programming questions with a local `llama3` model. The browser displays generated text as it arrives; a separate API endpoint accepts a UTF-8 source file for model-assisted review.

**Stack:** Python · FastAPI · Jinja2 · HTML · CSS · JavaScript · Ollama

## Run locally

Install [Ollama](https://ollama.com/), then download the model used in `app.py`:

```bash
ollama pull llama3
```

Keep Ollama running, using its desktop application or `ollama serve` in a separate terminal.

```bash
git clone https://github.com/AnmolShukla397/AI-Chatbot.git
cd AI-Chatbot
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m uvicorn app:app --host 127.0.0.1 --port 8000
```

Open **http://127.0.0.1:8000**. Start the server from the repository root so Jinja2 can find `templates/`.

## Request flow

```text
Browser → FastAPI → http://localhost:11434/api/generate → streamed plain text
```

| Route | Input | Response |
| --- | --- | --- |
| `GET /` | — | Chat page |
| `POST /chat` | JSON with a `message` string | Streamed programming assistance |
| `POST /upload` | Multipart UTF-8 source file in `file` | Streamed code explanation and suggestions |

The model name and Ollama URL are configured directly in `app.py`. The frontend uses `textContent` to display responses as plain text.

## Project map

```text
app.py               FastAPI routes and Ollama streaming
requirements.txt     Python dependencies
templates/index.html Chat page
static/script.js     Browser request and streaming logic
static/style.css     Interface styles
```

## Current scope

The current code does not implement a database, saved conversations, multi-turn model memory, accounts, or Markdown rendering. The API is intended for a local development environment and does not include production authentication or request limits.

## Troubleshooting

- **Cannot connect to Ollama:** confirm it is running at port 11434 and that `ollama list` includes `llama3`.
- **Cannot import the app:** run the Uvicorn command from the folder containing `app.py`.
- **Responses contain Markdown syntax:** the browser currently displays plain text rather than rendering Markdown.

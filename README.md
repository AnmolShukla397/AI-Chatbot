AI Chatbot (Free Local ChatGPT-Style Assistant)

A ChatGPT-like AI chatbot that runs completely free on your computer
using a local large language model. The project uses FastAPI for the
backend, a modern HTML/CSS/JavaScript interface, and a local AI model
powered by Ollama.

This means no API keys, no subscription, and no internet required after
setup.

------------------------------------------------------------------------

FEATURES

• Professional chat interface
• Streaming responses (AI types in real time)
• Enter key to send messages
• Markdown formatting (lists, headings, code blocks)
• Code block display support
• Error handling for server and AI issues
• Fully local AI (no API costs)
• Clean and responsive UI

------------------------------------------------------------------------

TECH STACK

Backend - Python - FastAPI

Frontend - HTML - CSS - JavaScript - Marked.js (Markdown renderer)

AI Engine - Ollama - Llama3 model

------------------------------------------------------------------------

PROJECT STRUCTURE

chatbot │ ├── app.py ├── requirements.txt │ └── templates └── index.html

------------------------------------------------------------------------

INSTALLATION GUIDE

1.  Install Python

Make sure Python 3.9 or newer is installed.

Check with: python –version

------------------------------------------------------------------------

2.  Install Ollama

Download and install Ollama from: https://ollama.com

Verify installation: ollama –version and give the command 'ollama serve'

------------------------------------------------------------------------

3.  Install AI Model

Download a free local model:

ollama pull llama3

This may take a few minutes depending on internet speed.

------------------------------------------------------------------------

4.  Install Python Dependencies

Open a terminal in the project folder and run:

pip install -r requirements.txt

Dependencies installed: - fastapi - uvicorn - requests - jinja2

------------------------------------------------------------------------

5.  Start the Chatbot Server

Run the backend server:

python -m uvicorn app:app --reload
You should see:

Uvicorn running on http://127.0.0.1:8000

------------------------------------------------------------------------

6.  Open the Chatbot

Open your browser and go to:

http://localhost:8000

Your chatbot should now load.

------------------------------------------------------------------------

HOW IT WORKS

1.  User sends a message in the web interface
2.  The frontend sends a request to the FastAPI backend
3.  The backend sends the prompt to Ollama
4.  Ollama generates the response using the Llama model
5.  The response streams back to the browser in real time

------------------------------------------------------------------------

EXAMPLE USAGE

User prompt: Explain Artificial Intelligence

AI response typically includes: • Definition • Key technologies •
Applications • Example code

------------------------------------------------------------------------

TROUBLESHOOTING

Error: command not found uvicorn

Run: pip install uvicorn

Or: python -m uvicorn app:app –reload

------------------------------------------------------------------------

Error connecting to AI

Make sure Ollama is running. Test with:

ollama run llama3

------------------------------------------------------------------------

Error loading ASGI app

Make sure you run the command inside the project folder:

python -m uvicorn app:app –reload

------------------------------------------------------------------------

FUTURE IMPROVEMENTS

Possible upgrades: • Chat history sidebar • Multiple conversations •
Code syntax highlighting • File uploads • Message regeneration •
Dark/light theme switch • Cloud deployment

------------------------------------------------------------------------

LICENSE

This project is open-source and free to use for learning and
experimentation.

------------------------------------------------------------------------

AUTHOR

Created as a simple local AI chatbot project using FastAPI and Ollama.

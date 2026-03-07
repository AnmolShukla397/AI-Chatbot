# Programming Helper Chatbot

## Overview

The Programming Helper Chatbot is a locally hosted AI chatbot designed specifically to assist with programming-related tasks. It runs entirely on your computer using open-source large language models through Ollama.

The system provides real-time streaming responses, remembers conversation history, and offers a professional web-based interface similar to modern AI chat platforms.

This chatbot is designed to work completely free without relying on paid APIs such as OpenAI.

The application uses a Python backend with FastAPI, a lightweight SQLite database for storing conversations, and a responsive HTML/CSS/JavaScript frontend.

---

# System Architecture

The application is divided into three main components:

1. Frontend (User Interface)
2. Backend (Server and AI communication)
3. Database (Conversation storage)

Each component works together to provide a smooth chatbot experience.

---

# Technology Stack

Frontend
HTML
CSS
JavaScript

Backend
Python
FastAPI
Uvicorn

AI Model
Ollama running open-source LLMs such as:

* Mistral
* Llama2
* Neural Chat
* CodeLlama

Database
SQLite

---

# Folder Structure

project-folder/

app.py
database.py
requirements.txt
README.md

templates/
  index.html

static/
  style.css
  script.js

---

# Backend Explanation

The backend is written in Python using FastAPI.

It performs several important tasks:

* Accepts user messages from the frontend
* Sends the prompt to the AI model through Ollama
* Streams the response back to the frontend
* Saves the conversation history in SQLite
* Handles errors and validation

---

# Backend Components

## FastAPI Server

FastAPI runs the web server and defines API routes.

Example route:

POST /chat

This endpoint receives a user message and returns the AI response.

---

## Ollama Integration

The chatbot communicates with Ollama through the local API.

Endpoint used:

http://localhost:11434/api/generate

The request contains:

* model name
* user prompt
* streaming enabled

Ollama then generates text and streams tokens back.

---

## Streaming Responses

Streaming allows the chatbot to type responses in real time instead of waiting for the entire message to finish.

The backend forwards each token from Ollama to the frontend using StreamingResponse.

This makes the chatbot feel much faster and more interactive.

---

## Database (SQLite)

SQLite stores conversation history so the chatbot can remember past messages.

Database file:

chat.db

Table schema:

messages

Columns

id
role
content
timestamp

Role can be:

user
assistant

Every message is saved after it is sent or generated.

---

# Frontend Explanation

The frontend is built using standard web technologies.

It provides a clean, professional chat interface where users can interact with the AI.

Main features include:

* Chat bubbles for messages
* Streaming typing effect
* Enter key to send messages
* Loading indicator
* Scrollable conversation history

---

# Frontend Components

## index.html

The main interface for the chatbot.

It contains:

* Chat container
* Message display area
* Text input box
* Send button

---

## style.css

Defines the visual design of the chatbot.

Features include:

* Dark modern interface
* Rounded message bubbles
* Clean typography
* Responsive layout

---

## script.js

Handles all frontend logic.

Responsibilities include:

* Capturing user input
* Sending messages to the backend
* Receiving streaming responses
* Displaying messages dynamically
* Auto-scrolling chat

---

# Message Flow

The message flow works like this:

1 User types a message

2 Frontend captures input

3 Message sent to backend API

4 Backend sends prompt to Ollama

5 Ollama generates response

6 Response streamed back token by token

7 Frontend displays text in real time

8 Message stored in SQLite database

---

# Running the Chatbot

## Step 1 Install Python

Make sure Python 3.9 or newer is installed.

Check with:

python --version

---

## Step 2 Install Ollama

Install Ollama from:

https://ollama.ai

After installation run:

ollama run mistral

This downloads and starts the model.

---

## Step 3 Install Dependencies

Open terminal inside the project folder.

Run:

pip install -r requirements.txt

---

## Step 4 Start the Backend Server

Run:

uvicorn app:app --reload

You should see:

Server running at http://127.0.0.1:8000

---

## Step 5 Open the Chatbot

Open your browser and go to:

http://127.0.0.1:8000

You will see the chatbot interface.

---

# Example Usage

User message:

How do I write a Python function?

Chatbot response:

Explanation of functions
Code example
Step-by-step description

The bot formats answers with paragraphs and code blocks.

---

# Error Handling

The chatbot includes several protections.

Connection errors

If Ollama is not running the chatbot shows:

Error connecting to AI model.

Invalid input

Empty messages are ignored.

Server errors

Handled with try-catch blocks in backend.

---

# Security and Validation

Basic protections are included.

Input sanitization
Prevents empty or malformed requests

Controlled API routes
Only valid endpoints are exposed

Local model usage
No data is sent to external services

---

# Advantages of This Chatbot

Runs completely offline

No API cost

Real-time streaming responses

Stores conversation history

Customizable frontend

Supports multiple open-source models

---

# Possible Improvements

Add user authentication

Add conversation threads

Add file upload for code analysis

Add syntax highlighting

Add markdown rendering

Add multi-model switching

Deploy on cloud server

---

# Future Enhancements

The chatbot can be extended into a full development assistant by adding:

Code execution sandbox

GitHub integration

Debugging tools

IDE plugins

Voice interaction

---

# Troubleshooting

Problem

command not found uvicorn

Solution

Run:

pip install uvicorn

---

Problem

Error connecting to AI

Solution

Make sure Ollama is running:

ollama run mistral

---

Problem

ASGI app error

Solution

Ensure the file is named:

app.py

and contains:

app = FastAPI()

---

# Conclusion

This Programming Helper Chatbot demonstrates how modern AI assistants can be built using only open-source tools.

The system combines FastAPI, Ollama, and a web interface to deliver a powerful local AI assistant capable of answering programming questions, explaining concepts, and generating code in real time.

It is lightweight, free, customizable, and can be expanded into a much more advanced AI development platform.

---

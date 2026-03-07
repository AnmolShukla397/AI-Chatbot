from fastapi import FastAPI, Request
from fastapi.responses import StreamingResponse
from fastapi.templating import Jinja2Templates
import requests
import json

app = FastAPI()

templates = Jinja2Templates(directory="templates")

OLLAMA_URL = "http://localhost:11434/api/generate"


@app.get("/")
async def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


@app.post("/chat")
async def chat(request: Request):

    data = await request.json()
    message = data.get("message")

    payload = {
        "model": "llama3",
        "prompt": message,
        "stream": True
    }

    def generate():

        with requests.post(OLLAMA_URL, json=payload, stream=True) as r:

            for line in r.iter_lines():

                if line:
                    chunk = json.loads(line.decode())

                    if "response" in chunk:
                        yield chunk["response"]

    return StreamingResponse(generate(), media_type="text/plain")
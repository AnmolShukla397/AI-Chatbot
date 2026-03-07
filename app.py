from fastapi import FastAPI, Request, UploadFile, File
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

    system_prompt = """
You are CodeMentor AI, an expert programming assistant.

Rules:
- Explain programming concepts clearly
- Provide code examples
- Format answers using markdown
- Wrap code in triple backticks
- If code is provided, analyze it carefully
"""

    prompt = system_prompt + "\nUser question: " + message

    payload = {
        "model": "llama3",
        "prompt": prompt,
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


@app.post("/upload")
async def upload_code(file: UploadFile = File(...)):

    content = await file.read()

    code = content.decode("utf-8")

    prompt = f"""
You are a senior software engineer.

Analyze the following code and give:

1. Explanation of what the code does
2. Possible bugs or issues
3. Suggestions for improvement
4. Optimized version if possible

Code:
{code}
"""

    payload = {
        "model": "llama3",
        "prompt": prompt,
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
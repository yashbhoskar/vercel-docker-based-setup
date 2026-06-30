import os
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

app = FastAPI()

# Safely resolve the absolute path to the templates directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
templates = Jinja2Templates(directory=os.path.join(BASE_DIR, "templates"))

@app.get("/", response_class=HTMLResponse)
async def render_screen(request: Request):
    return templates.TemplateResponse(
        "index.html", 
        {
            "request": request, 
            "title": "Hello from Vercel! 🚀",
            "message": "This is a Jinja2 template served by FastAPI."
        }
    )

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi import Request
import os

app = FastAPI()

# Get current directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Static Folder
app.mount("/static", StaticFiles(directory=os.path.join(BASE_DIR, "static")), name="static")

# Template Folder
templates = Jinja2Templates(directory=os.path.join(BASE_DIR, "templates"))


# Frontend Route
@app.get("/")
async def home():
    with open(os.path.join(BASE_DIR, "templates", "index.html"), "r", encoding="utf-8") as f:
        return HTMLResponse(f.read())


# Endpoint 1
@app.get("/message")
async def message():
    return {"message": "Hello From FastAPI 🚀"}


# Endpoint 2
@app.get("/name")
async def name():
    return {"name": "Shivam Kumar"}


# Endpoint 3
@app.get("/course")
async def course():
    return {"course": "FastAPI + Frontend Project"}


# Endpoint 4
@app.get("/status")
async def status():
    return {"status": "Server Running Successfully ✅"}
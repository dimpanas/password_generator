import random
import string
from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")


def generate_function(ln):
    characters = string.ascii_letters + string.digits + "!@#$%&*()_+"
    return "".join(random.choice(characters) for _ in range(ln))

@app.get("/", response_class=HTMLResponse)
def index(request: Request):
    return templates.TemplateResponse("index.html",{"request": request})

@app.get("/generate", response_class=HTMLResponse)
def generate(request: Request, length: str = None):
    error = None
    psw = None
    
    if not length:
        error = "Please enter a number."
    else:
        try:
            ln = int(length)
            if ln <= 0:
                error = "The length must be greater than zero."
            elif ln > 50:
                error = "The length is too long (maximum 50)."
            else:
                psw = generate_function(ln)
            
        except ValueError:
            error = "Invalid input. Please use numbers only."
    
    return templates.TemplateResponse("index.html",{"request": request, "password": psw, "error": error, "length": length})
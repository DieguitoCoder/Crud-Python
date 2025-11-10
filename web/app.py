from fastapi import FastAPI, Request, Form
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles

from database import SessionLocal
from crud import create_user, get_users, get_user_by_id, update_user, delete_user

app = FastAPI()
templates = Jinja2Templates(directory="web/templates")

# Ruta principal / usuarios
@app.get("/")
def home(request: Request):
    db = SessionLocal()
    users = get_users(db)
    return templates.TemplateResponse("index.html", {"request": request, "users": users})


# Crear usuario
@app.get("/create")
def create_form(request: Request):
    return templates.TemplateResponse("create.html", {"request": request})

@app.post("/create")
def create_submit(request: Request, name: str = Form(...), email: str = Form(...)):
    db = SessionLocal()
    create_user(db, name, email)
    return RedirectResponse("/", status_code=303)


# Editar usuario
@app.get("/edit/{user_id}")
def edit_form(request: Request, user_id: int):
    db = SessionLocal()
    user = get_user_by_id(db, user_id)
    return templates.TemplateResponse("edit.html", {"request": request, "user": user})

@app.post("/edit/{user_id}")
def edit_submit(request: Request, user_id: int, name: str = Form(...), email: str = Form(...)):
    db = SessionLocal()
    update_user(db, user_id, name, email)
    return RedirectResponse("/", status_code=303)


# Eliminar usuario
@app.get("/delete/{user_id}")
def delete_user_route(user_id: int):
    db = SessionLocal()
    delete_user(db, user_id)
    return RedirectResponse("/", status_code=303)

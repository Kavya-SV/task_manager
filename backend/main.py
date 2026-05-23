from fastapi import FastAPI, Request, Form
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from database import engine, SessionLocal
from models import Base, User, Task

app = FastAPI()

Base.metadata.create_all(bind=engine)

templates = Jinja2Templates(directory="templates")


@app.get("/")
def login_page(request: Request):
    return templates.TemplateResponse(
    request=request,
    name="login.html",
    context={}
)



@app.post("/register")
def register(username: str = Form(...), password: str = Form(...)):
    db: Session = SessionLocal()

    existing_user = db.query(User).filter(
        User.username == username
    ).first()

    if existing_user:
        return {"message": "Username already exists"}

    user = User(
        username=username,
        password=password
    )

    db.add(user)
    db.commit()

    return RedirectResponse(
        "/",
        status_code=303
    )
@app.get("/toggle-task/{task_id}/{username}")
def toggle_task(task_id: int, username: str):
    db = SessionLocal()

    task = db.query(Task).filter(
        Task.id == task_id
    ).first()

    if task:
        task.completed = not task.completed
        db.commit()

    return RedirectResponse(
        f"/dashboard/{username}",
        status_code=303
    )
@app.get("/register-page")
def register_page(request: Request):
    return templates.TemplateResponse(
        "register.html",
        {"request": request}
    )
@app.post("/login")
def login(username: str = Form(...), password: str = Form(...)):
    db: Session = SessionLocal()

    user = db.query(User).filter(
        User.username == username,
        User.password == password
    ).first()

    if not user:
        return {"message": "Invalid credentials"}

    return RedirectResponse(
        f"/dashboard/{username}",
        status_code=303
    )

@app.get("/complete-task/{task_id}/{username}")
def complete_task(task_id: int, username: str):
    db: Session = SessionLocal()

    task = db.query(Task).filter(
        Task.id == task_id
    ).first()

    if task:
        task.completed = True
        db.commit()

    return RedirectResponse(
        f"/dashboard/{username}",
        status_code=303
    )
@app.get("/dashboard/{username}")
def dashboard(request: Request, username: str):
    db: Session = SessionLocal()

    tasks = db.query(Task).filter(
        Task.owner == username
    ).all()

    return templates.TemplateResponse(
    request=request,
    name="dashboard.html",
    context={
        "tasks": tasks,
        "username": username
    }
)


@app.post("/add-task/{username}")
def add_task(username: str, title: str = Form(...)):
    db: Session = SessionLocal()

    task = Task(
        title=title,
        owner=username
    )

    db.add(task)
    db.commit()

    return RedirectResponse(
        f"/dashboard/{username}",
        status_code=303
    )


@app.get("/delete-task/{task_id}/{username}")
def delete_task(task_id: int, username: str):
    db: Session = SessionLocal()

    task = db.query(Task).filter(
        Task.id == task_id
    ).first()

    if task:
        db.delete(task)
        db.commit()

    return RedirectResponse(
        f"/dashboard/{username}",
        status_code=303
    )
from fastapi import APIRouter, HTTPException, Depends, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from sqlmodel import select
from ..database import SessionDep
from ..models import Todo
from ..auth import get_current_user, User
from fastapi.security import OAuth2PasswordRequestForm
from typing import Annotated
from fastapi import status
from . import templates

app_router = APIRouter()

@app_router.get("/app", response_class=HTMLResponse)
async def app(
    request: Request,
    user: Annotated[User, Depends(get_current_user)],
    db:SessionDep
):
    return templates.TemplateResponse(
        request=request, 
        name="app.html",
        context={
            "user": user
        }
    )

@app_router.get("/todos", response_class=HTMLResponse)
def get_user_todos(
    request: Request,
    db: SessionDep,
    user: Annotated[User, Depends(get_current_user)]
):
    todos = db.exec(select(Todo).where(Todo.user_id == user.id)).all()
    return templates.TemplateResponse(
        request=request,
        name="todos.html",
        context={
            "user": user,
            "todos": todos
        }
    )
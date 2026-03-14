from fastapi import FastAPI, Depends
from sqlalchemy.orm import selectinload
from .database import SessionLocal
from .models import Task, User, Category
from .schemas import TaskListResponse
from .cache import cache

app = FastAPI()

@app.get('/tasks', response_model=TaskListResponse, response_model_exclude_unset=True)
async def get_tasks(user_id: str, db: SessionLocal = Depends()):
    tasks = db.query(Task).options(selectinload(Task.category)).filter(Task.user_id == user_id).all()
    return {'tasks': tasks}

@app.get('/tasks_paginated')
async def get_tasks_paginated(limit: int = 10, offset: int = 0, db: SessionLocal = Depends()):
    tasks = db.query(Task).offset(offset).limit(limit).all()
    return tasks
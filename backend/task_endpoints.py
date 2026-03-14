from fastapi import APIRouter, HTTPException, Query, Depends
from sqlalchemy.orm import selectinload
from .models import Task
from .cache import cache
from .auth import get_current_user

router = APIRouter()

@router.get('/tasks', response_model=TaskList, response_model_exclude_unset=True)
def get_tasks(limit: int = Query(10, gt=0, le=100), cursor: int = Query(0, gt=0), current_user: User = Depends(get_current_user)):
    tasks = cache.get(f'tasks_{current_user.id}')
    if tasks is None:
        tasks = db.query(Task).options(selectinload(Task.user)).filter(Task.user_id == current_user.id, Task.id > cursor).limit(limit).all()
        cache.set(f'tasks_{current_user.id}', tasks, ttl=300)
    return tasks
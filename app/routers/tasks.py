from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session

from app.core.database import get_session
from app.models.task import Task, TaskCreate, TaskUpdate, TaskRead, TaskStatus, TaskPriority
from app import crud

router = APIRouter(prefix="/tasks", tags=["tasks"])


@router.post("/", response_model=TaskRead, status_code=status.HTTP_201_CREATED)
def create_task(
    task: TaskCreate,
    session: Session = Depends(get_session)
) -> Task:
    """Create a new task."""
    return crud.create_task(session=session, task=task)


@router.get("/", response_model=List[TaskRead])
def read_tasks(
    skip: int = 0,
    limit: int = 100,
    status: Optional[TaskStatus] = None,
    priority: Optional[TaskPriority] = None,
    session: Session = Depends(get_session)
) -> List[Task]:
    """Get all tasks with optional filtering by status and priority."""
    tasks = crud.get_tasks(
        session=session,
        skip=skip,
        limit=limit,
        status=status,
        priority=priority
    )
    return tasks


@router.get("/{task_id}", response_model=TaskRead)
def read_task(
    task_id: int,
    session: Session = Depends(get_session)
) -> Task:
    """Get a specific task by ID."""
    db_task = crud.get_task(session=session, task_id=task_id)
    if not db_task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task with id {task_id} not found"
        )
    return db_task


@router.put("/{task_id}", response_model=TaskRead)
def update_task(
    task_id: int,
    task: TaskUpdate,
    session: Session = Depends(get_session)
) -> Task:
    """Update a task by ID (full or partial update)."""
    db_task = crud.update_task(session=session, task_id=task_id, task_update=task)
    if not db_task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task with id {task_id} not found"
        )
    return db_task


@router.patch("/{task_id}", response_model=TaskRead)
def patch_task(
    task_id: int,
    task: TaskUpdate,
    session: Session = Depends(get_session)
) -> Task:
    """Partially update a task by ID."""
    db_task = crud.update_task(session=session, task_id=task_id, task_update=task)
    if not db_task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task with id {task_id} not found"
        )
    return db_task


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(
    task_id: int,
    session: Session = Depends(get_session)
) -> None:
    """Delete a task by ID."""
    success = crud.delete_task(session=session, task_id=task_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task with id {task_id} not found"
        )

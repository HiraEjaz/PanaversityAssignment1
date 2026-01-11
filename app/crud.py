from datetime import datetime, timezone
from typing import List, Optional
from sqlmodel import Session, select
from app.models.task import Task, TaskCreate, TaskUpdate, TaskStatus, TaskPriority


def create_task(session: Session, task: TaskCreate) -> Task:
    """Create a new task in the database."""
    db_task = Task.model_validate(task)
    session.add(db_task)
    session.commit()
    session.refresh(db_task)
    return db_task


def get_task(session: Session, task_id: int) -> Optional[Task]:
    """Get a task by ID."""
    return session.get(Task, task_id)


def get_tasks(
    session: Session,
    skip: int = 0,
    limit: int = 100,
    status: Optional[TaskStatus] = None,
    priority: Optional[TaskPriority] = None
) -> List[Task]:
    """Get all tasks with optional filtering."""
    statement = select(Task)

    if status:
        statement = statement.where(Task.status == status)
    if priority:
        statement = statement.where(Task.priority == priority)

    statement = statement.offset(skip).limit(limit)
    results = session.exec(statement)
    return results.all()


def update_task(
    session: Session,
    task_id: int,
    task_update: TaskUpdate
) -> Optional[Task]:
    """Update a task by ID."""
    db_task = session.get(Task, task_id)
    if not db_task:
        return None

    # Update only provided fields
    task_data = task_update.model_dump(exclude_unset=True)
    for key, value in task_data.items():
        setattr(db_task, key, value)

    # Update the updated_at timestamp
    db_task.updated_at = datetime.now(timezone.utc)

    session.add(db_task)
    session.commit()
    session.refresh(db_task)
    return db_task


def delete_task(session: Session, task_id: int) -> bool:
    """Delete a task by ID."""
    db_task = session.get(Task, task_id)
    if not db_task:
        return False

    session.delete(db_task)
    session.commit()
    return True


def get_tasks_by_status(session: Session, status: TaskStatus) -> List[Task]:
    """Get all tasks with a specific status."""
    statement = select(Task).where(Task.status == status)
    results = session.exec(statement)
    return results.all()


def get_tasks_by_priority(session: Session, priority: TaskPriority) -> List[Task]:
    """Get all tasks with a specific priority."""
    statement = select(Task).where(Task.priority == priority)
    results = session.exec(statement)
    return results.all()


def get_overdue_tasks(session: Session) -> List[Task]:
    """Get all tasks that are overdue."""
    now = datetime.now(timezone.utc)
    statement = select(Task).where(
        Task.due_date < now,
        Task.status != TaskStatus.COMPLETED
    )
    results = session.exec(statement)
    return results.all()

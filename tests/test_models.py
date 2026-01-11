import pytest
from datetime import datetime, timedelta, timezone
from sqlmodel import Session, select
from app.models.task import Task, TaskStatus, TaskPriority, TaskCreate, TaskUpdate


def test_task_creation(session: Session):
    """Test creating a task with required fields."""
    task = Task(
        title="Test Task",
        description="Test Description",
        status=TaskStatus.PENDING,
        priority=TaskPriority.HIGH
    )
    session.add(task)
    session.commit()
    session.refresh(task)

    assert task.id is not None
    assert task.title == "Test Task"
    assert task.description == "Test Description"
    assert task.status == TaskStatus.PENDING
    assert task.priority == TaskPriority.HIGH
    assert isinstance(task.created_at, datetime)
    assert isinstance(task.updated_at, datetime)


def test_task_default_values(session: Session):
    """Test task creation with default values."""
    task = Task(title="Minimal Task")
    session.add(task)
    session.commit()
    session.refresh(task)

    assert task.status == TaskStatus.PENDING
    assert task.priority == TaskPriority.MEDIUM
    assert task.description is None
    assert task.due_date is None


def test_task_with_due_date(session: Session):
    """Test creating a task with a due date."""
    due_date = datetime.now(timezone.utc) + timedelta(days=7)
    task = Task(
        title="Task with Due Date",
        due_date=due_date
    )
    session.add(task)
    session.commit()
    session.refresh(task)

    assert task.due_date is not None
    # Make both dates timezone-aware for comparison
    if task.due_date.tzinfo is None:
        task_due_date_aware = task.due_date.replace(tzinfo=timezone.utc)
    else:
        task_due_date_aware = task.due_date
    assert abs((task_due_date_aware - due_date).total_seconds()) < 1


def test_task_status_enum():
    """Test all task status enum values."""
    assert TaskStatus.PENDING == "pending"
    assert TaskStatus.IN_PROGRESS == "in_progress"
    assert TaskStatus.COMPLETED == "completed"


def test_task_priority_enum():
    """Test all task priority enum values."""
    assert TaskPriority.LOW == "low"
    assert TaskPriority.MEDIUM == "medium"
    assert TaskPriority.HIGH == "high"


def test_task_title_max_length():
    """Test task title respects max length constraint."""
    # This should work
    task = Task(title="A" * 200)
    assert len(task.title) == 200

    # SQLModel will validate in production with Pydantic
    with pytest.raises(Exception):
        task_invalid = Task(title="A" * 201)
        task_invalid.model_validate(task_invalid)


def test_task_create_schema():
    """Test TaskCreate schema validation."""
    task_data = TaskCreate(
        title="New Task",
        description="Task description",
        status=TaskStatus.PENDING,
        priority=TaskPriority.HIGH
    )
    assert task_data.title == "New Task"
    assert task_data.description == "Task description"


def test_task_update_schema():
    """Test TaskUpdate schema with partial updates."""
    update_data = TaskUpdate(
        title="Updated Title",
        status=TaskStatus.COMPLETED
    )
    assert update_data.title == "Updated Title"
    assert update_data.status == TaskStatus.COMPLETED
    assert update_data.description is None
    assert update_data.priority is None


def test_task_query(session: Session):
    """Test querying tasks from database."""
    # Create multiple tasks
    task1 = Task(title="Task 1", priority=TaskPriority.HIGH)
    task2 = Task(title="Task 2", priority=TaskPriority.LOW)
    task3 = Task(title="Task 3", priority=TaskPriority.HIGH)

    session.add(task1)
    session.add(task2)
    session.add(task3)
    session.commit()

    # Query all tasks
    statement = select(Task)
    results = session.exec(statement).all()
    assert len(results) == 3

    # Query by priority
    statement = select(Task).where(Task.priority == TaskPriority.HIGH)
    high_priority_tasks = session.exec(statement).all()
    assert len(high_priority_tasks) == 2


def test_task_update(session: Session):
    """Test updating a task."""
    task = Task(title="Original Title", status=TaskStatus.PENDING)
    session.add(task)
    session.commit()
    session.refresh(task)

    task_id = task.id
    original_created_at = task.created_at

    # Update task
    task.title = "Updated Title"
    task.status = TaskStatus.COMPLETED
    task.updated_at = datetime.now(timezone.utc)
    session.add(task)
    session.commit()
    session.refresh(task)

    assert task.id == task_id
    assert task.title == "Updated Title"
    assert task.status == TaskStatus.COMPLETED
    assert task.created_at == original_created_at
    assert task.updated_at > original_created_at


def test_task_delete(session: Session):
    """Test deleting a task."""
    task = Task(title="Task to Delete")
    session.add(task)
    session.commit()
    task_id = task.id

    session.delete(task)
    session.commit()

    # Verify task is deleted
    statement = select(Task).where(Task.id == task_id)
    result = session.exec(statement).first()
    assert result is None

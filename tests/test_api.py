import pytest
from datetime import datetime, timedelta, timezone
from fastapi.testclient import TestClient


def test_read_root(client: TestClient):
    """Test the root endpoint."""
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert "message" in data
    assert "docs" in data


def test_health_check(client: TestClient):
    """Test the health check endpoint."""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_create_task(client: TestClient):
    """Test creating a new task."""
    task_data = {
        "title": "Test Task",
        "description": "This is a test task",
        "status": "pending",
        "priority": "high"
    }
    response = client.post("/api/v1/tasks/", json=task_data)
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == task_data["title"]
    assert data["description"] == task_data["description"]
    assert data["status"] == task_data["status"]
    assert data["priority"] == task_data["priority"]
    assert "id" in data
    assert "created_at" in data
    assert "updated_at" in data


def test_create_task_minimal(client: TestClient):
    """Test creating a task with minimal data."""
    task_data = {"title": "Minimal Task"}
    response = client.post("/api/v1/tasks/", json=task_data)
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Minimal Task"
    assert data["status"] == "pending"
    assert data["priority"] == "medium"


def test_create_task_with_due_date(client: TestClient):
    """Test creating a task with a due date."""
    due_date = (datetime.now(timezone.utc) + timedelta(days=7)).isoformat()
    task_data = {
        "title": "Task with Due Date",
        "due_date": due_date
    }
    response = client.post("/api/v1/tasks/", json=task_data)
    assert response.status_code == 201
    data = response.json()
    assert data["due_date"] is not None


def test_create_task_invalid_title(client: TestClient):
    """Test creating a task with invalid title (too long)."""
    task_data = {"title": "A" * 201}
    response = client.post("/api/v1/tasks/", json=task_data)
    assert response.status_code == 422


def test_get_task(client: TestClient):
    """Test getting a task by ID."""
    # Create a task first
    task_data = {"title": "Task to Get"}
    create_response = client.post("/api/v1/tasks/", json=task_data)
    task_id = create_response.json()["id"]

    # Get the task
    response = client.get(f"/api/v1/tasks/{task_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == task_id
    assert data["title"] == "Task to Get"


def test_get_task_not_found(client: TestClient):
    """Test getting a non-existent task."""
    response = client.get("/api/v1/tasks/99999")
    assert response.status_code == 404


def test_get_all_tasks(client: TestClient):
    """Test getting all tasks."""
    # Create multiple tasks
    for i in range(3):
        client.post("/api/v1/tasks/", json={"title": f"Task {i}"})

    response = client.get("/api/v1/tasks/")
    assert response.status_code == 200
    data = response.json()
    assert len(data) >= 3


def test_get_tasks_with_pagination(client: TestClient):
    """Test getting tasks with pagination."""
    # Create multiple tasks
    for i in range(5):
        client.post("/api/v1/tasks/", json={"title": f"Task {i}"})

    # Test with limit
    response = client.get("/api/v1/tasks/?skip=0&limit=2")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2

    # Test with skip
    response = client.get("/api/v1/tasks/?skip=2&limit=2")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2


def test_get_tasks_by_status(client: TestClient):
    """Test filtering tasks by status."""
    # Create tasks with different statuses
    client.post("/api/v1/tasks/", json={"title": "Pending Task", "status": "pending"})
    client.post("/api/v1/tasks/", json={"title": "Completed Task", "status": "completed"})

    response = client.get("/api/v1/tasks/?status=pending")
    assert response.status_code == 200
    data = response.json()
    assert all(task["status"] == "pending" for task in data)


def test_get_tasks_by_priority(client: TestClient):
    """Test filtering tasks by priority."""
    # Create tasks with different priorities
    client.post("/api/v1/tasks/", json={"title": "High Priority", "priority": "high"})
    client.post("/api/v1/tasks/", json={"title": "Low Priority", "priority": "low"})

    response = client.get("/api/v1/tasks/?priority=high")
    assert response.status_code == 200
    data = response.json()
    assert all(task["priority"] == "high" for task in data)


def test_update_task(client: TestClient):
    """Test updating a task."""
    # Create a task
    task_data = {"title": "Original Title", "status": "pending"}
    create_response = client.post("/api/v1/tasks/", json=task_data)
    task_id = create_response.json()["id"]

    # Update the task
    update_data = {"title": "Updated Title", "status": "completed"}
    response = client.put(f"/api/v1/tasks/{task_id}", json=update_data)
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Updated Title"
    assert data["status"] == "completed"


def test_update_task_partial(client: TestClient):
    """Test partial update of a task."""
    # Create a task
    task_data = {"title": "Task", "description": "Description", "priority": "low"}
    create_response = client.post("/api/v1/tasks/", json=task_data)
    task_id = create_response.json()["id"]

    # Partial update (only status)
    update_data = {"status": "in_progress"}
    response = client.put(f"/api/v1/tasks/{task_id}", json=update_data)
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "in_progress"
    assert data["title"] == "Task"
    assert data["description"] == "Description"
    assert data["priority"] == "low"


def test_update_task_not_found(client: TestClient):
    """Test updating a non-existent task."""
    update_data = {"title": "Updated"}
    response = client.put("/api/v1/tasks/99999", json=update_data)
    assert response.status_code == 404


def test_patch_task(client: TestClient):
    """Test patching (partial update) a task."""
    # Create a task
    task_data = {"title": "Task to Patch", "description": "Original", "priority": "low"}
    create_response = client.post("/api/v1/tasks/", json=task_data)
    task_id = create_response.json()["id"]

    # Patch only the status
    patch_data = {"status": "completed"}
    response = client.patch(f"/api/v1/tasks/{task_id}", json=patch_data)
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "completed"
    assert data["title"] == "Task to Patch"
    assert data["description"] == "Original"
    assert data["priority"] == "low"


def test_patch_task_not_found(client: TestClient):
    """Test patching a non-existent task."""
    patch_data = {"status": "completed"}
    response = client.patch("/api/v1/tasks/99999", json=patch_data)
    assert response.status_code == 404


def test_delete_task(client: TestClient):
    """Test deleting a task."""
    # Create a task
    task_data = {"title": "Task to Delete"}
    create_response = client.post("/api/v1/tasks/", json=task_data)
    task_id = create_response.json()["id"]

    # Delete the task
    response = client.delete(f"/api/v1/tasks/{task_id}")
    assert response.status_code == 204

    # Verify task is deleted
    get_response = client.get(f"/api/v1/tasks/{task_id}")
    assert get_response.status_code == 404


def test_delete_task_not_found(client: TestClient):
    """Test deleting a non-existent task."""
    response = client.delete("/api/v1/tasks/99999")
    assert response.status_code == 404


def test_task_lifecycle(client: TestClient):
    """Test complete task lifecycle: create, read, update, delete."""
    # Create
    create_data = {
        "title": "Lifecycle Task",
        "description": "Testing full lifecycle",
        "priority": "medium"
    }
    create_response = client.post("/api/v1/tasks/", json=create_data)
    assert create_response.status_code == 201
    task_id = create_response.json()["id"]

    # Read
    read_response = client.get(f"/api/v1/tasks/{task_id}")
    assert read_response.status_code == 200
    assert read_response.json()["title"] == "Lifecycle Task"

    # Update
    update_data = {"status": "in_progress"}
    update_response = client.put(f"/api/v1/tasks/{task_id}", json=update_data)
    assert update_response.status_code == 200
    assert update_response.json()["status"] == "in_progress"

    # Complete
    complete_data = {"status": "completed"}
    complete_response = client.put(f"/api/v1/tasks/{task_id}", json=complete_data)
    assert complete_response.status_code == 200
    assert complete_response.json()["status"] == "completed"

    # Delete
    delete_response = client.delete(f"/api/v1/tasks/{task_id}")
    assert delete_response.status_code == 204

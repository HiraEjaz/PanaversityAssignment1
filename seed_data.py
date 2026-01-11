"""
Seed script to populate the database with sample tasks.
"""
from datetime import datetime, timedelta, timezone
from sqlmodel import Session
from app.core.database import engine
from app.models.task import Task, TaskStatus, TaskPriority


def seed_database():
    """Add sample tasks to the database."""

    sample_tasks = [
        Task(
            title="Complete API Documentation",
            description="Write comprehensive documentation for all API endpoints",
            status=TaskStatus.IN_PROGRESS,
            priority=TaskPriority.HIGH,
            due_date=datetime.now(timezone.utc) + timedelta(days=3)
        ),
        Task(
            title="Set up CI/CD Pipeline",
            description="Configure GitHub Actions for automated testing and deployment",
            status=TaskStatus.PENDING,
            priority=TaskPriority.HIGH,
            due_date=datetime.now(timezone.utc) + timedelta(days=7)
        ),
        Task(
            title="Write Unit Tests",
            description="Increase test coverage to 95%",
            status=TaskStatus.COMPLETED,
            priority=TaskPriority.MEDIUM,
            due_date=datetime.now(timezone.utc) - timedelta(days=2)
        ),
        Task(
            title="Code Review - Authentication Module",
            description="Review pull request #42 for authentication improvements",
            status=TaskStatus.PENDING,
            priority=TaskPriority.HIGH,
            due_date=datetime.now(timezone.utc) + timedelta(days=1)
        ),
        Task(
            title="Update Dependencies",
            description="Update all npm and pip packages to latest stable versions",
            status=TaskStatus.PENDING,
            priority=TaskPriority.LOW,
            due_date=datetime.now(timezone.utc) + timedelta(days=14)
        ),
        Task(
            title="Database Performance Optimization",
            description="Add indexes and optimize slow queries",
            status=TaskStatus.IN_PROGRESS,
            priority=TaskPriority.MEDIUM,
            due_date=datetime.now(timezone.utc) + timedelta(days=5)
        ),
        Task(
            title="Implement Rate Limiting",
            description="Add rate limiting middleware to prevent API abuse",
            status=TaskStatus.PENDING,
            priority=TaskPriority.MEDIUM,
            due_date=datetime.now(timezone.utc) + timedelta(days=10)
        ),
        Task(
            title="Security Audit",
            description="Conduct security audit and fix vulnerabilities",
            status=TaskStatus.PENDING,
            priority=TaskPriority.HIGH,
            due_date=datetime.now(timezone.utc) + timedelta(days=4)
        ),
        Task(
            title="Refactor User Service",
            description="Clean up user service code and improve maintainability",
            status=TaskStatus.COMPLETED,
            priority=TaskPriority.LOW,
            due_date=datetime.now(timezone.utc) - timedelta(days=5)
        ),
        Task(
            title="Add Logging and Monitoring",
            description="Implement structured logging and set up monitoring dashboards",
            status=TaskStatus.IN_PROGRESS,
            priority=TaskPriority.MEDIUM,
            due_date=datetime.now(timezone.utc) + timedelta(days=6)
        ),
        Task(
            title="Design Database Schema for Analytics",
            description="Create schema for analytics and reporting features",
            status=TaskStatus.PENDING,
            priority=TaskPriority.LOW,
            due_date=datetime.now(timezone.utc) + timedelta(days=20)
        ),
        Task(
            title="Fix Bug #127 - Login Issue",
            description="Users unable to login with special characters in password",
            status=TaskStatus.COMPLETED,
            priority=TaskPriority.HIGH,
            due_date=datetime.now(timezone.utc) - timedelta(days=1)
        ),
        Task(
            title="Mobile App Integration",
            description="Add API endpoints for mobile app features",
            status=TaskStatus.PENDING,
            priority=TaskPriority.MEDIUM,
            due_date=datetime.now(timezone.utc) + timedelta(days=15)
        ),
        Task(
            title="Team Meeting - Sprint Planning",
            description="Plan tasks for next sprint and assign responsibilities",
            status=TaskStatus.COMPLETED,
            priority=TaskPriority.MEDIUM,
            due_date=datetime.now(timezone.utc) - timedelta(days=3)
        ),
        Task(
            title="Update README with Setup Instructions",
            description="Add detailed setup instructions for new developers",
            status=TaskStatus.COMPLETED,
            priority=TaskPriority.LOW,
            due_date=datetime.now(timezone.utc) - timedelta(days=1)
        ),
    ]

    with Session(engine) as session:
        # Check if data already exists
        from sqlmodel import select
        existing_count = len(session.exec(select(Task)).all())

        if existing_count > 0:
            print(f"INFO: Database already contains {existing_count} tasks.")
            print(f"INFO: Adding {len(sample_tasks)} more sample tasks...")

        # Add all sample tasks
        for task in sample_tasks:
            session.add(task)

        session.commit()
        print(f"SUCCESS: Added {len(sample_tasks)} sample tasks to the database!")

        # Show summary
        all_tasks = session.exec(select(Task)).all()
        print(f"\nDatabase Summary:")
        print(f"   Total tasks: {len(all_tasks)}")

        pending = len([t for t in all_tasks if t.status == TaskStatus.PENDING])
        in_progress = len([t for t in all_tasks if t.status == TaskStatus.IN_PROGRESS])
        completed = len([t for t in all_tasks if t.status == TaskStatus.COMPLETED])

        print(f"   - Pending: {pending}")
        print(f"   - In Progress: {in_progress}")
        print(f"   - Completed: {completed}")

        high = len([t for t in all_tasks if t.priority == TaskPriority.HIGH])
        medium = len([t for t in all_tasks if t.priority == TaskPriority.MEDIUM])
        low = len([t for t in all_tasks if t.priority == TaskPriority.LOW])

        print(f"\n   Priority breakdown:")
        print(f"   - High: {high}")
        print(f"   - Medium: {medium}")
        print(f"   - Low: {low}")


if __name__ == "__main__":
    print("Seeding database with sample tasks...")
    print("=" * 50)
    seed_database()
    print("=" * 50)
    print("Done!")
    print("\nYou can now view the tasks at: http://localhost:8000/api/v1/tasks/")
    print("Or visit the API docs at: http://localhost:8000/docs")

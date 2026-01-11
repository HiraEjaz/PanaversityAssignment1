# Task Management API

A production-ready RESTful API for task management built with FastAPI, SQLModel, and PostgreSQL.

## Features

- Full CRUD operations (Create, Read, Update, Delete)
- PostgreSQL database with connection pooling
- PATCH endpoint for partial updates
- Pagination and filtering
- Input validation with Pydantic
- Comprehensive test suite (31 tests, 85% coverage)
- Interactive API documentation
- Automatic database table creation
- Sample data seeding
- **Jira Integration** - List tasks, change status, add comments, get descriptions

## Tech Stack

- **FastAPI** - Modern, fast web framework
- **SQLModel** - SQL database ORM with Pydantic integration
- **PostgreSQL** - Production database (Neon)
- **Pytest** - Testing framework
- **Pydantic** - Data validation
- **Uvicorn** - ASGI server

## Quick Start

### Prerequisites

- Python 3.13+
- PostgreSQL database (or use the provided Neon connection)
- UV package manager

### Installation

1. **Install dependencies:**
```bash
uv pip install -e ".[dev]"
```

2. **Configure database:**

Copy `.env.example` to `.env` and configure your database credentials:
```bash
cp .env.example .env
# Edit .env with your actual credentials
```

See `.env.example` for the required environment variables.

3. **Run tests:**
```bash
pytest -v
```

4. **Start the server:**
```bash
uvicorn app.main:app --reload
```

Server will start at: http://127.0.0.1:8000

5. **View API documentation:**
```
http://localhost:8000/docs
```

### Seed Database (Optional)

Add sample tasks to the database:
```bash
python seed_data.py
```

This adds 15 sample tasks with various statuses and priorities.

## API Endpoints

Base URL: `/api/v1/tasks`

| Method | Endpoint | Description | Status |
|--------|----------|-------------|--------|
| POST | `/api/v1/tasks/` | Create new task | 201 |
| GET | `/api/v1/tasks/` | List all tasks (paginated) | 200 |
| GET | `/api/v1/tasks/{id}` | Get task by ID | 200/404 |
| PUT | `/api/v1/tasks/{id}` | Update task (full/partial) | 200/404 |
| PATCH | `/api/v1/tasks/{id}` | Partial update | 200/404 |
| DELETE | `/api/v1/tasks/{id}` | Delete task | 204/404 |

### Query Parameters

- `skip` (int) - Number of records to skip (default: 0)
- `limit` (int) - Maximum records to return (default: 100)
- `status` (enum) - Filter by status: `pending`, `in_progress`, `completed`
- `priority` (enum) - Filter by priority: `low`, `medium`, `high`

## Task Model

```json
{
  "id": 1,
  "title": "string (max 200 chars)",
  "description": "string (optional)",
  "status": "pending | in_progress | completed",
  "priority": "low | medium | high",
  "due_date": "2026-01-15T10:00:00Z (optional)",
  "created_at": "2026-01-11T16:00:00Z",
  "updated_at": "2026-01-11T16:00:00Z"
}
```

## Usage Examples

### Create a Task

```bash
curl -X POST "http://localhost:8000/api/v1/tasks/" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Complete project documentation",
    "description": "Write comprehensive API docs",
    "priority": "high",
    "status": "in_progress"
  }'
```

### List All Tasks

```bash
curl "http://localhost:8000/api/v1/tasks/"
```

### Filter by Status

```bash
curl "http://localhost:8000/api/v1/tasks/?status=pending"
```

### Filter by Priority

```bash
curl "http://localhost:8000/api/v1/tasks/?priority=high"
```

### Pagination

```bash
# First 5 tasks
curl "http://localhost:8000/api/v1/tasks/?limit=5"

# Skip first 5, get next 5
curl "http://localhost:8000/api/v1/tasks/?skip=5&limit=5"
```

### Get Single Task

```bash
curl "http://localhost:8000/api/v1/tasks/1"
```

### Update Task (PUT)

```bash
curl -X PUT "http://localhost:8000/api/v1/tasks/1" \
  -H "Content-Type: application/json" \
  -d '{"status": "completed"}'
```

### Partial Update (PATCH)

```bash
curl -X PATCH "http://localhost:8000/api/v1/tasks/1" \
  -H "Content-Type: application/json" \
  -d '{"status": "completed"}'
```

### Delete Task

```bash
curl -X DELETE "http://localhost:8000/api/v1/tasks/1"
```

## Project Structure

```
assignment1/
├── app/
│   ├── core/
│   │   ├── config.py       # Configuration and settings
│   │   └── database.py     # Database engine and sessions
│   ├── models/
│   │   └── task.py         # Task model and schemas
│   ├── routers/
│   │   └── tasks.py        # API endpoints
│   ├── crud.py             # CRUD operations
│   └── main.py             # FastAPI application
├── tests/
│   ├── conftest.py         # Test fixtures
│   ├── test_models.py      # Model tests (11 tests)
│   └── test_api.py         # API tests (20 tests)
├── .env                    # Environment variables
├── pyproject.toml          # Dependencies
├── pytest.ini              # Pytest configuration
├── seed_data.py            # Database seed script
└── README.md               # This file
```

## Testing

### Run All Tests

```bash
pytest -v
```

**Result:** 31/31 tests passing (85% coverage)

### Run with Coverage

```bash
pytest --cov=app --cov-report=html
```

View coverage report: `htmlcov/index.html`

### Test Breakdown

- **Model Tests (11):** Task creation, validation, enums, queries
- **API Tests (20):** All endpoints, filters, pagination, error handling

## Database Configuration

### Connection Pooling

```python
pool_size=10              # Persistent connections
max_overflow=20           # Additional connections
pool_recycle=3600         # Recycle after 1 hour
pool_timeout=30           # Connection timeout
pool_pre_ping=True        # Verify before use
```

### Schema

The database table is created automatically on startup:

```sql
CREATE TABLE task (
    id SERIAL PRIMARY KEY,
    title VARCHAR(200) NOT NULL,
    description TEXT,
    status VARCHAR(20) NOT NULL DEFAULT 'pending',
    priority VARCHAR(20) NOT NULL DEFAULT 'medium',
    due_date TIMESTAMP WITH TIME ZONE,
    created_at TIMESTAMP WITH TIME ZONE NOT NULL,
    updated_at TIMESTAMP WITH TIME ZONE NOT NULL
);
```

## Development

### Start Development Server

```bash
uvicorn app.main:app --reload
```

### Run Tests in Watch Mode

```bash
pytest --watch
```

### Check Code Coverage

```bash
pytest --cov=app --cov-report=term-missing
```

## Production Deployment

### Environment Variables

Set these environment variables in production:

```bash
DATABASE_URL=postgresql://user:password@host:5432/dbname
ENVIRONMENT=production
API_V1_PREFIX=/api/v1
PROJECT_NAME="Task Management API"
```

### Run in Production

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers 4
```

## Troubleshooting

### Database Connection Issues

If you get connection errors:

1. Check that PostgreSQL is running
2. Verify DATABASE_URL in `.env`
3. Ensure database exists
4. Check network connectivity (for cloud databases)

### Port Already in Use

```bash
# Use different port
uvicorn app.main:app --port 8001 --reload
```

### Module Not Found

```bash
# Reinstall dependencies
uv pip install -e ".[dev]"
```

## API Documentation

Once the server is running, visit:

- **Swagger UI:** http://localhost:8000/docs
- **ReDoc:** http://localhost:8000/redoc
- **OpenAPI JSON:** http://localhost:8000/api/v1/openapi.json

## Sample Data

The database includes 16 sample tasks:

- **8 Pending tasks** - Various priorities and due dates
- **3 In Progress tasks** - Active work items
- **5 Completed tasks** - Finished tasks

Priority distribution:
- 5 High priority tasks
- 7 Medium priority tasks
- 4 Low priority tasks

## Jira Integration

The project includes full Jira Cloud integration for seamless task management.

### Features

- ✅ List assigned Jira tasks
- ✅ Get task descriptions and details
- ✅ Change task status (transitions)
- ✅ Add comments with user mentions
- ✅ Assign tasks to users
- ✅ Search with JQL queries

### Quick Usage

```python
import sys
sys.path.insert(0, '../.claude/skills/jira-integration/scripts')
from jira_client import JiraClient

client = JiraClient()

# List your tasks
issues = client.search_issues('assignee = currentUser()')['issues']

# Get task details
issue = client.get_issue('DSX-7314')

# Add comment
client.add_comment('DSX-7314', 'Working on this!')

# Change status
client.transition_issue('DSX-7314', 'Done')
```

See `JIRA_SUMMARY.md` for complete documentation and examples.

---

## Current Status

| Component | Status |
|-----------|--------|
| Database | PostgreSQL (Neon) ✓ |
| Connection | Working with SSL ✓ |
| Tests | 31/31 passing ✓ |
| Coverage | 85% ✓ |
| Endpoints | 6 (including PATCH) ✓ |
| Sample Data | 16 tasks ✓ |
| Jira Integration | Working (5 tasks found) ✓ |

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Run tests: `pytest -v`
5. Submit a pull request

## License

MIT License

## Support

For issues or questions:
- Check `/docs` endpoint for API documentation
- Review test files for usage examples
- Run `pytest -v` to verify setup

---

**Built with FastAPI, SQLModel, and PostgreSQL**

Start using the API: http://localhost:8000/docs

# TaskMaster

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Test Coverage](https://img.shields.io/badge/coverage-90%25-brightgreen.svg)

Master your tasks with ease and efficiency.

## Features

- ✓ User Registration and Login
- ✓ Task Creation
- ✓ Task Editing
- ✓ Task Deletion
- ✓ Task Completion Tracking
- ✓ Task Prioritization
- ✓ Task Notifications
- ✓ Task Categorization
- ✓ Task Search

## Quick Start

```bash
# Step 1: Clone the repository
git clone https://github.com/yourusername/taskmaster.git

# Step 2: Navigate to the project directory
cd taskmaster

# Step 3: Run the application using Docker Compose
docker-compose up --build
```

## Prerequisites

| Tool       | Version |
|------------|---------|
| Docker     | 20.10+  |
| Docker Compose | 1.29+  |
| Node.js    | 16.x+   |

## Docker Compose Setup

```yaml
version: '3.8'
services:
  web:
    build: .
    ports:
      - '3000:3000'
    environment:
      - DATABASE_URL=postgres://user:password@db:5432/taskmaster
  db:
    image: postgres:15
    environment:
      POSTGRES_USER: user
      POSTGRES_PASSWORD: password
      POSTGRES_DB: taskmaster
  redis:
    image: redis:7
```

## API Usage Examples

### Register a New User
```bash
curl -X POST https://api.taskmaster.com/api/v1/auth/register \
-H 'Content-Type: application/json' \
-d '{"email": "user@example.com", "password": "securepassword"}'
```

### Create a New Task
```bash
curl -X POST https://api.taskmaster.com/api/v1/tasks \
-H 'Authorization: Bearer <access_token>' \
-H 'Content-Type: application/json' \
-d '{"title": "New Task", "description": "Task description", "due_date": "2023-10-10", "priority": "high", "category_id": "some-uuid"}'
```

## Environment Variables

| Name              | Required | Default | Description                             |
|-------------------|----------|---------|-----------------------------------------|
| DATABASE_URL      | Yes      |         | Connection URL for the PostgreSQL database |
| REDIS_URL         | No       | redis://localhost:6379 | URL for the Redis instance              |
| JWT_SECRET        | Yes      |         | Secret key for JWT token encryption     |

## Architecture Diagram

```mermaid
graph TD;
  A[User] -->|Interacts with| B[Frontend]
  B -->|API calls| C[Backend]
  C -->|Reads/Writes| D[Database]
  C -->|Caches| E[Redis]
```

## Tech Stack

| Component     | Technology         |
|---------------|--------------------|
| Backend       | Python, FastAPI    |
| Frontend      | Next.js, TypeScript|
| Database      | PostgreSQL, Redis  |
| Infrastructure| Docker, Nginx      |

## Documentation

For more detailed information, please refer to the [docs](docs/) folder.
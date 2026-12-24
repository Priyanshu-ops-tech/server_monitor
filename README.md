# Server Monitoring System

A containerized backend monitoring system built with Python, FastAPI, SQLite, and Docker Compose.

It continuously monitors a backend service, tracks its health and system metrics, stores monitoring records, and exposes REST APIs to retrieve monitoring data.

## Architecture

```text
              Docker Compose Network

    ┌──────────────┐       HTTP GET       ┌──────────────┐
    │   Monitor    │ ───────────────────> │   Backend    │
    │  Container   │                      │  Container   │
    └──────┬───────┘                      └──────┬───────┘
           │                                    │
           │         Shared SQLite Volume       │
           └──────────────┬─────────────────────┘
                          │
                    monitor.db
                          │
                    ┌─────┴─────┐
                    │ FastAPI   │
                    │ REST APIs │
                    └───────────┘
```

### How it works

1. The monitor service periodically sends HTTP requests to the backend's `/health` endpoint.
2. It measures response time and collects CPU, RAM, and disk usage using `psutil`.
3. It classifies the backend status as `UP`, `DEGRADED`, or `DOWN`.
4. After three consecutive request failures, the backend is marked as `DOWN`.
5. Monitoring records are stored in SQLite.
6. The FastAPI backend reads the shared database and exposes REST APIs for retrieving monitoring information.

Both containers share the SQLite database through a Docker bind mount.

## Tech Stack

- Python
- FastAPI
- SQLite
- Docker
- Docker Compose
- Requests
- psutil

## Getting Started

### Prerequisites

- Docker
- Docker Compose

### Run the project

Clone the repository:

```bash
git clone https://github.com/Priyanshu-ops-tech/server_monitor.git
cd server_monitor
```

Build and start the containers:

```bash
docker compose up --build -d
```

Check container status:

```bash
docker compose ps
```

View monitor logs:

```bash
docker compose logs -f monitor
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Check backend health |
| GET | `/metrics` | Retrieve monitoring records |
| GET | `/metrics/latest` | Retrieve the latest monitoring record |
| GET | `/metrics/summary` | Retrieve aggregated monitoring statistics |

### Examples

Retrieve the latest 10 records:

```bash
curl "http://localhost:8000/metrics?limit=10"
```

Retrieve the latest record:

```bash
curl http://localhost:8000/metrics/latest
```

Retrieve monitoring summary:

```bash
curl http://localhost:8000/metrics/summary
```

Interactive API documentation:

```text
http://localhost:8000/docs
```

The metrics endpoint supports a configurable limit between 1 and 1000 records.

## Failure Detection

The monitor checks the backend every 5 seconds.

- `UP`: Backend responds successfully.
- `DEGRADED`: A request fails or the backend returns a non-success status.
- `DOWN`: Three consecutive request failures are detected.

### Test failure detection

Stop the backend:

```bash
docker compose stop backend
```

Observe monitor logs:

```bash
docker compose logs -f monitor
```

Restart the backend:

```bash
docker compose start backend
```

The monitor should detect recovery and resume recording healthy metrics.

## Stop the project

```bash
docker compose down
```

Monitoring data is stored in the local `data/` directory and persists across container restarts.

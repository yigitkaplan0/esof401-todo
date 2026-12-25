# ESOF401 Todo API

Student ID: 20232022916

This app is a small to-do list service built with FastAPI. Users can add tasks and see the list. It has no user interface; all requests are made through the API. Tasks are kept in memory, so the list is reset when the app restarts.

## Tools
- Docker: packages the app and starts all services together with Docker Compose.
- GitHub Actions: installs, tests and builds the Docker image on every push to main.
- Prometheus + Grafana: Prometheus collects the metrics, Grafana shows them on a dashboard.

## Run
```bash
git clone https://github.com/yigitkaplan0/esof401-todo
cd esof401-todo
docker compose up -d --build
```

- API: http://localhost:8000/docs
- Prometheus: http://localhost:9090
- Grafana: http://localhost:3000 (first login: admin / admin)

The Grafana dashboard is loaded automatically.

## Endpoints
- GET /health: returns the status of the app.
- GET /todos: lists all tasks.
- POST /todos?title=homework: adds a task. Returns 400 if the title is empty.
- GET /error: returns a 500 error on purpose, for testing.
- GET /metrics: exposes metrics for Prometheus.

## Test
```bash
pip install -r requirements.txt
python -m pytest
```

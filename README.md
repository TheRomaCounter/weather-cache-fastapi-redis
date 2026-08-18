# Asynchronous Weather Telemetry Cache Engine

A lightweight, containerized microservice built with Python and FastAPI that implements smart caching decorators using Redis as a high-speed volatile data layer to cache server responses and minimize network bottlenecks.

## 🛠️ Tech Stack
* **FastAPI** — High-performance asynchronous Web API framework.
* **Redis (Async)** — Ultra-fast in-memory Key-Value engine utilized for temporal data caching and endpoint optimization.
* **Pydantic Settings** — Environment variable validation schemas.
* **Docker & Docker Compose** — Orchestration stack with isolated application bridges.

## 📐 Caching Infrastructure Flow

```mermaid
graph TD
    User -->|GET /api/weather/city| FastAPI[FastAPI App]
    FastAPI -->|GET city_key| Redis[(Redis Cache Store)]
    Redis -->|Cache Hit: Returns JSON data| FastAPI
    FastAPI -->|Returns cached data with 0ms latency| User

    Redis -->|Cache Miss: Key not found| FastAPI
    FastAPI -->|Generates/Fetches real telemetry data| FastAPI
    FastAPI -->|SET city_key -> JSON EX 600| Redis
    FastAPI -->|Returns live data| User
```

## 📂 Project Structure

```text
weather_cache/
├── app/
│   ├── templates/
│   │   └── index.html    # Single-page dynamic web layout
│   ├── config.py         # Infrastructure configuration properties
│   └── main.py           # Core caching endpoints and lifecycle routing
├── .env.example          # Volatile parameter blueprint schemas
├── .gitignore            # Git filtration manifest setups
├── Dockerfile            # Lightweight Python runtime container rules
└── docker-compose.yml    # Complete system deployment manifest
```

## 🚀 Getting Started

### Prerequisites
Make sure **Docker Desktop** is currently active on your environment.

### Installation & Launch

1. Go to the project directory:
   ```bash
   cd weather_cache
   ```

2. Initialize your configuration parameters:
   ```bash
   cp .env.example .env
   ```

3. Spin up the containers:
   ```bash
   docker compose up -d --build
   ```

Once deployed, access the interface dashboard at:
👉 **http://localhost:8000**

## 🧪 System Endpoints

* **`GET /`** — Serves the reactive single-page user dashboard.
* **`GET /api/weather/{city}`** — Polls the server for targeted city data, evaluating active Redis memory addresses to fulfill caching optimizations.

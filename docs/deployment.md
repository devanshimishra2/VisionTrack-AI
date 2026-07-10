# Deployment Diagram

```mermaid
flowchart LR
  User --> NGINX[NGINX Reverse Proxy]
  NGINX --> Web[Next.js]
  NGINX --> API[FastAPI]
  API --> DB[(PostgreSQL/PostGIS)]
  API --> Cache[(Redis)]
  API --> MQ[(RabbitMQ)]
  Worker[Celery Worker] --> DB
  Worker --> Cache
  Worker --> MQ
  Worker --> Storage[(MinIO)]
```

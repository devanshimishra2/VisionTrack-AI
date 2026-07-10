# VisionTrack AI Architecture

```mermaid
flowchart LR
  Cam[Cameras / RTSP / Uploads / Mobile IP] --> Ingest[Ingestion API]
  Ingest --> Queue[(Redis / RabbitMQ)]
  Queue --> Worker[AI Worker]
  Worker --> DB[(PostgreSQL + PostGIS)]
  Worker --> Storage[(MinIO)]
  DB --> API[FastAPI]
  API --> Web[Next.js Dashboard]
  Web --> API
  Web --> Map[Leaflet / OpenStreetMap]
```

The platform separates ingestion, analysis, persistence, and presentation. The API owns auth, CRUD, search, and analytics; the worker owns model execution and post-processing; the web tier focuses on operator workflows and investigation UX.

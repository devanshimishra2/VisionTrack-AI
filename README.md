# VisionTrack AI

VisionTrack AI is a production-oriented multi-camera video analytics platform for CCTV, RTSP, webcams, mobile IP cameras, uploaded video, and cloud object storage ingestion. It runs locally with FastAPI, Next.js, SQLite, local file storage, and the built-in AI pipeline, while still keeping the Docker stack available as an optional deployment path.

## What is included

- FastAPI backend with JWT auth, RBAC, OpenAPI docs, and modular routes.
- Next.js dashboard with landing page, analytics, live monitoring, alerts, reports, maps, and admin views.
- AI pipeline endpoints for YOLOv11, ByteTrack/DeepSORT, FastReID/OSNet, EasyOCR, and investigation search intent.
- SQLite-backed local database with the same production schema, plus optional Postgres/PostGIS support for deployment.
- Local file uploads for videos and generated artifacts.
- Optional Docker Compose stack for deployment, but not required for local development.
- CI pipeline for linting, tests, and Docker build.

## Quick start

1. Use the committed `.env.local` defaults or edit them for your machine.
2. Start the backend with `scripts/start-backend.ps1`.
3. Start the frontend with `scripts/start-frontend.ps1`.
4. Open the web app at `http://localhost:3000` and the API docs at `http://localhost:8000/docs`.

## Helper scripts

- `scripts/start-backend.ps1` starts the FastAPI backend locally.
- `scripts/start-frontend.ps1` starts the Next.js frontend locally.
- `scripts/start-local.ps1` starts both local services.
- `scripts/stop-local.ps1` stops local Node and Python processes.
- `scripts/validate-compose.ps1` validates the compose file if you choose to use Docker later.
- `scripts/start-stack.ps1` and `scripts/stop-stack.ps1` remain for optional Docker deployment.

## Project layout

- `apps/web` - Next.js frontend.
- `services/api` - FastAPI service and database models.
- `services/worker` - optional Celery worker and AI pipeline jobs.
- `infra/nginx` - reverse proxy config for optional Docker deployment.
- `docs` - architecture, ER, AI pipeline, and deployment diagrams.

## Architecture

See [docs/architecture.md](docs/architecture.md), [docs/database-er.md](docs/database-er.md), [docs/ai-pipeline.md](docs/ai-pipeline.md), and [docs/deployment.md](docs/deployment.md).

## Environment variables

See `.env.example` for the complete list.

## Testing

- Backend: `pytest`.
- Frontend: `npm test` inside `apps/web`.
- Local integration: run `scripts/start-local.ps1` and verify `http://localhost:3000` plus `http://localhost:8000/docs`.

## Future enhancements

- Distributed model serving with Triton or vLLM.
- Video chunking and resumable upload support for very large archives.
- Multi-tenant isolation, billing, and usage metering.
- Edge deployment bundles for low-latency camera sites.

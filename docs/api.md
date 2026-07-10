# API Documentation

The backend exposes REST endpoints under `/api` and is documented automatically in Swagger/OpenAPI at `/docs` and `/openapi.json`.

## Core routes

- `POST /api/auth/register` - create a user.
- `POST /api/auth/login` - obtain a JWT access token.
- `GET /api/auth/me` - current user profile.
- `GET /api/users` - admin-only user listing.
- `GET /api/cameras` - list cameras.
- `POST /api/cameras` - create a camera.
- `GET /api/videos` - list videos.
- `POST /api/videos` - register a video record.
- `POST /api/videos/upload` - secure video upload to MinIO.
- `POST /api/search` - normalize AI search queries.
- `GET /api/tracking/{entity_id}` - entity timeline lookup.
- `GET /api/alerts` - alert list.
- `GET /api/reports` - investigation reports.
- `POST /api/reports/generate` - create a report payload.
- `GET /api/maps/summary` - map payload.
- `GET /api/admin/overview` - admin overview metrics.

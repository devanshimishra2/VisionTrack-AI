# Docker Instructions

- Build and start the entire stack with `docker compose up --build`.
- Stop the stack with `docker compose down`.
- View logs for a service with `docker compose logs -f api` or `docker compose logs -f web`.
- The NGINX reverse proxy exposes the application on port 80.

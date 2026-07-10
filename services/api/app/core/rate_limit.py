from collections import defaultdict, deque
from datetime import datetime, timedelta, timezone

from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import JSONResponse


class RateLimitMiddleware(BaseHTTPMiddleware):
    def __init__(self, app, limit: int = 120, window_seconds: int = 60):
        super().__init__(app)
        self.limit = limit
        self.window_seconds = window_seconds
        self._requests: dict[str, deque[datetime]] = defaultdict(deque)

    async def dispatch(self, request: Request, call_next):
        client_ip = request.client.host if request.client else "anonymous"
        now = datetime.now(timezone.utc)
        window_start = now - timedelta(seconds=self.window_seconds)
        request_times = self._requests[client_ip]

        while request_times and request_times[0] < window_start:
            request_times.popleft()

        if len(request_times) >= self.limit:
            return JSONResponse(status_code=429, content={"detail": "Rate limit exceeded"})

        request_times.append(now)
        return await call_next(request)

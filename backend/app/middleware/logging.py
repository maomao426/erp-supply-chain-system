from loguru import logger
import time
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from starlette.responses import Response


class LoggingMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next) -> Response:
        start_time = time.time()

        logger.info(f"[{request.method}] {request.url.path}")

        try:
            response = await call_next(request)
        except Exception as e:
            logger.error(f"Request failed: {request.url.path} - {e}")
            raise

        duration = (time.time() - start_time) * 1000
        logger.info(f"[{request.method}] {request.url.path} -> {response.status_code} ({duration:.2f}ms)")

        return response

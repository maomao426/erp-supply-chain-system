from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from starlette.responses import Response
import json


class ErrorHandlerMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next) -> Response:
        try:
            response = await call_next(request)
            return response
        except Exception as e:
            return Response(
                content=json.dumps({
                    "code": 500,
                    "message": "Internal Server Error",
                    "detail": str(e),
                }),
                status_code=500,
                media_type="application/json",
            )

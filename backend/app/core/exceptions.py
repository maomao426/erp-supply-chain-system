"""统一异常处理与标准错误响应结构。

用法 (main.py):
    from app.core.exceptions import register_exception_handlers
    register_exception_handlers(app)

异常体系:
    AppException           - 业务异常, 携带 code/message/detail, HTTP 200 返回业务错误码
    NotFoundException      - 资源不存在 (HTTP 404)
    AuthenticationException- 认证失败 (HTTP 401)
    PermissionDeniedException - 权限不足 (HTTP 403)
    ValidationException    - 参数校验失败 (HTTP 422)

所有错误统一返回:
    { "code": <int|string>, "message": <str>, "detail": <any> }
"""
from typing import Any, Optional

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse


# =========================================================
# 异常类
# =========================================================

class AppException(Exception):
    """业务异常基类。"""

    def __init__(
        self,
        code: Any = "BUSINESS_ERROR",
        message: str = "业务处理失败",
        detail: Optional[Any] = None,
        status_code: int = 200,
    ):
        self.code = code
        self.message = message
        self.detail = detail
        self.status_code = status_code
        super().__init__(message)


class NotFoundException(AppException):
    def __init__(self, message: str = "资源不存在", detail: Optional[Any] = None):
        super().__init__(code="NOT_FOUND", message=message, detail=detail, status_code=404)


class AuthenticationException(AppException):
    def __init__(self, message: str = "认证失败", detail: Optional[Any] = None):
        super().__init__(code="UNAUTHORIZED", message=message, detail=detail, status_code=401)


class PermissionDeniedException(AppException):
    def __init__(self, message: str = "权限不足", detail: Optional[Any] = None):
        super().__init__(code="FORBIDDEN", message=message, detail=detail, status_code=403)


class ValidationException(AppException):
    def __init__(self, message: str = "参数校验失败", detail: Optional[Any] = None):
        super().__init__(code="VALIDATION_ERROR", message=message, detail=detail, status_code=422)


# =========================================================
# 标准响应
# =========================================================

def _error_body(code: Any, message: str, detail: Any = None) -> dict:
    body = {"code": code, "message": message}
    if detail is not None:
        body["detail"] = detail
    return body


# =========================================================
# 注册全局异常处理
# =========================================================

def register_exception_handlers(app: FastAPI) -> None:
    @app.exception_handler(AppException)
    async def _handle_app_exception(_: Request, exc: AppException):
        return JSONResponse(
            status_code=exc.status_code,
            content=_error_body(exc.code, exc.message, exc.detail),
        )

    @app.exception_handler(PermissionDeniedException)
    async def _handle_forbidden(_: Request, exc: PermissionDeniedException):
        return JSONResponse(
            status_code=403,
            content=_error_body(exc.code, exc.message, exc.detail),
        )

    @app.exception_handler(AuthenticationException)
    async def _handle_unauthorized(_: Request, exc: AuthenticationException):
        return JSONResponse(
            status_code=401,
            content=_error_body(exc.code, exc.message, exc.detail),
        )

    # 兜底: 未捕获的服务器异常
    @app.exception_handler(Exception)
    async def _handle_unexpected(_: Request, exc: Exception):
        return JSONResponse(
            status_code=500,
            content=_error_body("INTERNAL_ERROR", "服务器内部错误", str(exc) or exc.__class__.__name__),
        )

from typing import Any, Optional
from datetime import datetime, timezone


def get_current_time() -> datetime:
    return datetime.now(timezone.utc)


def format_datetime(dt: Optional[datetime] = None) -> str:
    if dt is None:
        dt = get_current_time()
    return dt.strftime("%Y-%m-%d %H:%M:%S")


def generate_order_no(prefix: str = "ORD") -> str:
    from datetime import datetime
    import random
    now = datetime.now()
    timestamp = now.strftime("%Y%m%d%H%M%S")
    random_num = str(random.randint(1000, 9999))
    return f"{prefix}{timestamp}{random_num}"


def paginate(page: int = 1, page_size: int = 20) -> dict[str, int]:
    page = max(1, page)
    page_size = min(max(1, page_size), 100)
    return {"offset": (page - 1) * page_size, "limit": page_size}


def success_response(data: Any = None, message: str = "success") -> dict:
    return {"code": 0, "message": message, "data": data}


def error_response(message: str = "error", code: int = -1, data: Any = None) -> dict:
    return {"code": code, "message": message, "data": data}

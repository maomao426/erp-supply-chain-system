class UserRole:
    USER = "user"
    ADMIN = "admin"
    SUPERADMIN = "superadmin"


class OrderStatus:
    PENDING = "pending"
    APPROVED = "approved"
    REJECTED = "rejected"
    COMPLETED = "completed"
    CANCELLED = "cancelled"


class StockType:
    IN = "in"
    OUT = "out"
    TRANSFER = "transfer"


class ResponseCode:
    SUCCESS = 0
    BAD_REQUEST = 400
    UNAUTHORIZED = 401
    FORBIDDEN = 403
    NOT_FOUND = 404
    INTERNAL_ERROR = 500

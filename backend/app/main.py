from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from app.config.settings import settings
from app.core.exceptions import register_exception_handlers
from app.middleware.operation_log import OperationLogMiddleware
from app.modules.auth.router import router as auth_router
from app.modules.auth.dependency import get_current_user
from app.modules.auth.schema import UserResponse
from app.api.routes.user_roles import router as user_roles_router
from app.api.routes.roles import router as roles_router
from app.api.routes.permissions import router as permissions_router
from app.api.routes.purchases import router as purchases_router
from app.api.routes.users import router as users_router
from app.api.routes.sales import router as sales_router
from app.api.routes.inventory import router as inventory_router
from app.api.routes.menus import router as menus_router
from app.api.routes.suppliers import router as suppliers_router
from app.api.routes.customers import router as customers_router
from app.api.routes.finance import router as finance_router
from app.api.routes.report import router as report_router
from app.api.routes.ai import router as ai_router
from app.api.routes.ai_agent import router as ai_agent_router
from app.api.routes.operation_logs import router as operation_logs_router
from app.api.routes.data_permissions import router as data_permissions_router
from app.api.routes.products import router as products_router
from app.api.routes.categories import router as categories_router
from app.api.routes.warehouses import router as warehouses_router

app = FastAPI(
    title="ERP System",
    version="0.1.0",
    description="企业ERP供应链管理系统",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.add_middleware(
    OperationLogMiddleware
)

# =========================================================
# 全局异常处理
# =========================================================
register_exception_handlers(app)


# =========================================================
# 健康检查
# =========================================================

@app.get(
    "/health",
    tags=["系统"],
    summary="健康检查",
)
def health():
    return {"status": "ok", "app": settings.APP_NAME, "version": settings.APP_VERSION}


# =========================================================
# 认证模块
# =========================================================

app.include_router(
    auth_router,
    prefix="/api",
)


# =========================================================
# RBAC - 角色模块
# =========================================================

app.include_router(
    roles_router,
    prefix="/api",
)

app.include_router(
    permissions_router,
    prefix="/api",
)

app.include_router(
    user_roles_router,
    prefix="/api",
)

app.include_router(
    purchases_router,
    prefix="/api",
)

app.include_router(
    sales_router,
    prefix="/api",
)

app.include_router(
    inventory_router,
    prefix="/api",
)

app.include_router(
    users_router,
    prefix="/api",
)

app.include_router(
    menus_router,
    prefix="/api",
)

app.include_router(
    suppliers_router,
    prefix="/api",
)


app.include_router(
    customers_router,
    prefix="/api"
)


app.include_router(
    finance_router,
    prefix="/api"
)


app.include_router(
    report_router,
    prefix="/api"
)

app.include_router(
    ai_agent_router,
    prefix="/api"
)

app.include_router(
    data_permissions_router,
    prefix="/api"
)

app.include_router(
    operation_logs_router,
    prefix="/api"
)


# =========================================================
# 产品 / 分类 / 仓库 模块
# =========================================================

app.include_router(
    products_router,
    prefix="/api"
)

app.include_router(
    categories_router,
    prefix="/api"
)

app.include_router(
    warehouses_router,
    prefix="/api"
)


# =========================================================
# 当前登录用户
# =========================================================

@app.get(
    "/auth/me",
    response_model=UserResponse,
    tags=["认证"],
    summary="获取当前登录用户",
)
def get_me(
    current_user=Depends(get_current_user),
):
    return {
        "id": current_user.id,
        "username": current_user.username,
        "email": current_user.email,
        "roles": [
            user_role.role.code
            for user_role in current_user.user_roles
        ],
        "permissions": [
            role_permission.permission.code
            for user_role in current_user.user_roles
            for role_permission in user_role.role.role_permissions
        ],
    }





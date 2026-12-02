from fastapi import APIRouter

from app.routers.auth import router as auth_router
from app.routers.system import router as system_router
from app.routers.user import router as user_router
from app.routers.role import router as role_router
from app.routers.menu import router as menu_router
from app.routers.department import router as department_router
from app.routers.warehouse import router as warehouse_router
from app.routers.category import router as category_router
from app.routers.product import router as product_router
from app.routers.supplier import router as supplier_router
from app.routers.customer import router as customer_router
from app.routers.purchase import router as purchase_router
from app.routers.inventory import router as inventory_router
from app.routers.sales import router as sales_router
from app.routers.finance import router as finance_router
from app.routers.report import router as report_router
from app.routers.file import router as file_router
from app.routers.notification import router as notification_router
from app.routers.audit import router as audit_router
from app.config.settings import settings


def register_routers(app: APIRouter):
    app.include_router(auth_router, prefix=settings.API_PREFIX)
    app.include_router(system_router, prefix=settings.API_PREFIX)
    app.include_router(user_router, prefix=settings.API_PREFIX)
    app.include_router(role_router, prefix=settings.API_PREFIX)
    app.include_router(menu_router, prefix=settings.API_PREFIX)
    app.include_router(department_router, prefix=settings.API_PREFIX)
    app.include_router(warehouse_router, prefix=settings.API_PREFIX)
    app.include_router(category_router, prefix=settings.API_PREFIX)
    app.include_router(product_router, prefix=settings.API_PREFIX)
    app.include_router(supplier_router, prefix=settings.API_PREFIX)
    app.include_router(customer_router, prefix=settings.API_PREFIX)
    app.include_router(purchase_router, prefix=settings.API_PREFIX)
    app.include_router(inventory_router, prefix=settings.API_PREFIX)
    app.include_router(sales_router, prefix=settings.API_PREFIX)
    app.include_router(finance_router, prefix=settings.API_PREFIX)
    app.include_router(report_router, prefix=settings.API_PREFIX)
    app.include_router(file_router, prefix=settings.API_PREFIX)
    app.include_router(notification_router, prefix=settings.API_PREFIX)
    app.include_router(audit_router, prefix=settings.API_PREFIX)

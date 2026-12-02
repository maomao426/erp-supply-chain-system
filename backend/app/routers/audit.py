from fastapi import APIRouter

router = APIRouter(prefix="/audit", tags=["审计日志"])

@router.get("/")
async def list_audit_logs():
    return {"data": []}

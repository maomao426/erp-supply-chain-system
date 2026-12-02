from starlette.middleware.base import BaseHTTPMiddleware
from fastapi import Request

from app.database.session import SessionLocal
from app.api.services.operation_log_service import OperationLogService


class OperationLogMiddleware(BaseHTTPMiddleware):


    async def dispatch(
        self,
        request: Request,
        call_next
    ):

        response = await call_next(request)


        db = None

        try:

            db = SessionLocal()


            username = "anonymous"

            user_id = None


            # ===============================
            # 获取 JWT 用户信息
            # ===============================

            try:

                auth_header = request.headers.get(
                    "Authorization"
                )


                if (
                    auth_header
                    and auth_header.startswith("Bearer ")
                ):

                    token = auth_header.replace(
                        "Bearer ",
                        ""
                    )


                    from app.modules.auth.security import (
                        decode_access_token
                    )


                    payload = decode_access_token(
                        token
                    )


                    username = payload.get(
                        "sub",
                        "anonymous"
                    )


                    # 当前JWT只保存username
                    # user_id后续可以根据username查询数据库


            except Exception:

                pass



            log_data = {

                "user_id": user_id,

                "username": username,

                "module":
                    request.url.path.split("/")[2]
                    if len(request.url.path.split("/")) > 2
                    else "system",


                "operation": "访问接口",


                "method": request.method,


                "url": str(request.url),


                "ip":
                    request.client.host
                    if request.client
                    else None,

            }


            OperationLogService.create_log(
                db,
                log_data
            )


        except Exception:

            pass


        finally:

            if db:

                db.close()



        return response
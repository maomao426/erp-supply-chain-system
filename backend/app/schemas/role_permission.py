from pydantic import BaseModel, ConfigDict


class PermissionSimpleResponse(BaseModel):

    id: int

    name: str

    code: str

    description: str | None = None

    model_config = ConfigDict(
        from_attributes=True
    )


class RolePermissionResponse(BaseModel):

    id: int

    role_id: int

    permission_id: int

    permission: PermissionSimpleResponse

    model_config = ConfigDict(
        from_attributes=True
    )
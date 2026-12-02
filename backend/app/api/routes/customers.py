from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.session import get_session
from app.models.customer import Customer
from app.api.schemas.customer import (
    CustomerCreate,
    CustomerUpdate,
    CustomerResponse,
)

from app.api.services.customer_service import (
    get_customers,
    get_customer,
    create_customer,
    update_customer,
    delete_customer,
)

from app.modules.auth.dependency import (
    require_permission,
    get_current_user
)
from app.models.user import User
from app.modules.auth.data_scope import apply_data_scope

router = APIRouter(
    prefix="/customers",
    tags=["客户管理"],
)



@router.get(
    "",
    response_model=list[CustomerResponse],
    dependencies=[
        Depends(
            require_permission("customer:read")
        )
    ],
)
def list_customers(
    db: Session = Depends(get_session),
    current_user: User = Depends(get_current_user),
):

    query = db.query(Customer)

    query = apply_data_scope(
        db,
        query,
        Customer,
        current_user
    )

    return query.all()



@router.get(
    "/{customer_id}",
    response_model=CustomerResponse,
    dependencies=[
        Depends(
            require_permission("customer:read")
        )
    ],
)
def get_customer_detail(
    customer_id: int,
    db: Session = Depends(get_session),
):

    customer = get_customer(
        db,
        customer_id
    )


    if not customer:

        raise HTTPException(
            status_code=404,
            detail="客户不存在"
        )


    return customer



@router.post(
    "",
    response_model=CustomerResponse,
    dependencies=[
        Depends(
            require_permission("customer:create")
        )
    ],
)
def create_customer_api(
    data: CustomerCreate,
    db: Session = Depends(get_session),
    current_user: User = Depends(get_current_user),
):

    customer = create_customer(
        db=db,
        name=data.name,
        code=data.code,
        contact_name=data.contact_name,
        phone=data.phone,
        address=data.address,
        level=data.level,
        status=data.status,
        user_id=current_user.id
    )


    if customer is None:

        raise HTTPException(
            status_code=400,
            detail="客户编号已存在"
        )


    return customer



@router.put(
    "/{customer_id}",
    response_model=CustomerResponse,
    dependencies=[
        Depends(
            require_permission("customer:update")
        )
    ],
)
def update_customer_api(
    customer_id:int,
    data:CustomerUpdate,
    db:Session=Depends(get_session),
):

    customer = update_customer(
        db,
        customer_id,
        data.model_dump(
            exclude_unset=True
        )
    )


    if customer == "code_exists":

        raise HTTPException(
            status_code=400,
            detail="客户编号已存在"
        )


    if not customer:

        raise HTTPException(
            status_code=404,
            detail="客户不存在"
        )


    return customer



@router.delete(
    "/{customer_id}",
    dependencies=[
        Depends(
            require_permission("customer:delete")
        )
    ],
)
def delete_customer_api(
    customer_id:int,
    db:Session=Depends(get_session),
):

    customer = delete_customer(
        db,
        customer_id
    )


    if not customer:

        raise HTTPException(
            status_code=404,
            detail="客户不存在"
        )


    return {
        "message":"客户删除成功",
        "customer_id":customer_id
    }
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from fastapi import Body
from app.database.session import get_session
from app.models.inventory import Inventory

from app.modules.auth.dependency import require_permission
from app.modules.auth.data_scope import apply_data_scope
from app.models.user import User
from app.modules.auth.dependency import get_current_user

router = APIRouter(
    prefix="/inventory",
    tags=["库存管理"],
)


@router.get(
    "",
    dependencies=[
        Depends(
            require_permission("inventory:read")
        )
    ],
)
def get_inventory(
    db: Session = Depends(get_session),
    current_user: User = Depends(get_current_user)
):

    query = db.query(Inventory)

    query = apply_data_scope(
    db,
    query,
    Inventory,
    current_user
)

    items = query.all()


    return {

        "total": len(items),

        "items": [

            {
                "id": item.id,
                "product_name": item.product_name,
                "sku": item.sku,
                "quantity": item.quantity,
                "warehouse": item.warehouse,
                "status": item.status,
                "created_time": item.created_time,

            }

            for item in items

        ]

    }

@router.delete(
    "/{inventory_id}",
    dependencies=[
        Depends(
            require_permission("inventory:delete")
        )
    ],
)
def delete_inventory(
    inventory_id: int,
    db: Session = Depends(get_session)
):


    inventory = db.query(
        Inventory
    ).filter(
        Inventory.id == inventory_id
    ).first()


    if not inventory:

        return {
            "message": "库存不存在"
        }


    db.delete(inventory)

    db.commit()


    return {

        "message": "库存删除成功",

        "inventory_id": inventory_id

    }


@router.post(
    "",
    dependencies=[
        Depends(
            require_permission("inventory:create")
        )
    ],
)
def create_inventory(
    data: dict = Body(...),
    db: Session = Depends(get_session),
    current_user: User = Depends(get_current_user)
):

    inventory = Inventory(

        product_name=data["product_name"],

        sku=data["sku"],

        quantity=data["quantity"],

        warehouse=data["warehouse"],

        status=data.get(
            "status",
            "normal"
        ),
        
        user_id=current_user.id
    )


    db.add(inventory)

    db.commit()

    db.refresh(inventory)


    return {

        "id": inventory.id,

        "product_name": inventory.product_name,

        "sku": inventory.sku,

        "quantity": inventory.quantity,

        "warehouse": inventory.warehouse,

        "status": inventory.status,

        "message": "库存创建成功"

    }

@router.put(
    "/{inventory_id}",
    dependencies=[
        Depends(
            require_permission("inventory:update")
        )
    ],
)
def update_inventory(
    inventory_id: int,
    data: dict = Body(...),
    db: Session = Depends(get_session)
):

    inventory = db.query(
        Inventory
    ).filter(
        Inventory.id == inventory_id
    ).first()


    if not inventory:

        return {
            "message": "库存不存在"
        }


    inventory.product_name = data.get(
        "product_name",
        inventory.product_name
    )


    inventory.sku = data.get(
        "sku",
        inventory.sku
    )


    inventory.quantity = data.get(
        "quantity",
        inventory.quantity
    )


    inventory.warehouse = data.get(
        "warehouse",
        inventory.warehouse
    )


    inventory.status = data.get(
        "status",
        inventory.status
    )


    db.commit()

    db.refresh(inventory)


    return {

        "id": inventory.id,

        "message": "库存修改成功"

    }
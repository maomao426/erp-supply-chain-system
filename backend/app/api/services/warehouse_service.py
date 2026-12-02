from sqlalchemy.orm import Session

from app.models.warehouse import Warehouse


def get_warehouses(
    db: Session,
    keyword: str = "",
):
    query = db.query(Warehouse)

    if keyword:
        query = query.filter(
            (Warehouse.name.like(f"%{keyword}%"))
            | (Warehouse.code.like(f"%{keyword}%"))
        )

    return (
        query
        .order_by(Warehouse.id.desc())
        .all()
    )


def get_warehouse(
    db: Session,
    warehouse_id: int,
):
    return (
        db.query(Warehouse)
        .filter(Warehouse.id == warehouse_id)
        .first()
    )


def get_warehouse_by_code(
    db: Session,
    code: str,
):
    return (
        db.query(Warehouse)
        .filter(Warehouse.code == code)
        .first()
    )


def create_warehouse(
    db: Session,
    data,
):
    existing = get_warehouse_by_code(db, data.code)

    if existing:
        return None

    warehouse = Warehouse(
        name=data.name,
        code=data.code,
        location=data.location,
        manager=data.manager,
        phone=data.phone,
        capacity=data.capacity,
        is_active=data.is_active,
        description=data.description,
    )

    db.add(warehouse)
    db.commit()
    db.refresh(warehouse)

    return warehouse


def update_warehouse(
    db: Session,
    warehouse_id: int,
    data: dict,
):
    warehouse = get_warehouse(db, warehouse_id)

    if not warehouse:
        return None

    if "code" in data:
        existing = get_warehouse_by_code(db, data["code"])

        if existing and existing.id != warehouse_id:
            return "code_exists"

    for key in [
        "name",
        "code",
        "location",
        "manager",
        "phone",
        "capacity",
        "is_active",
        "description",
    ]:
        if key in data:
            setattr(warehouse, key, data[key])

    db.commit()
    db.refresh(warehouse)

    return warehouse


def delete_warehouse(
    db: Session,
    warehouse_id: int,
):
    warehouse = get_warehouse(db, warehouse_id)

    if not warehouse:
        return None

    db.delete(warehouse)
    db.commit()

    return warehouse

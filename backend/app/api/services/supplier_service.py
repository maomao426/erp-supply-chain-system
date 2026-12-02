from sqlalchemy.orm import Session

from app.models.supplier import Supplier


def get_suppliers(
    db: Session,
):
    return (
        db.query(Supplier)
        .order_by(Supplier.id.desc())
        .all()
    )


def get_supplier(
    db: Session,
    supplier_id: int,
):
    return (
        db.query(Supplier)
        .filter(
            Supplier.id == supplier_id
        )
        .first()
    )


def get_supplier_by_code(
    db: Session,
    code: str,
):
    return (
        db.query(Supplier)
        .filter(
            Supplier.code == code
        )
        .first()
    )


def create_supplier(
    db: Session,
    name: str,
    code: str,
    contact_name: str | None = None,
    phone: str | None = None,
    address: str | None = None,
    status: str = "active",
    user_id: int | None = None,
):
    existing = get_supplier_by_code(
        db,
        code,
    )

    if existing:
        return None

    supplier = Supplier(
        name=name,
        code=code,
        contact_name=contact_name,
        phone=phone,
        address=address,
        status=status,
        user_id=user_id
    )

    db.add(supplier)

    db.commit()

    db.refresh(supplier)

    return supplier


def update_supplier(
    db: Session,
    supplier_id: int,
    data: dict,
):
    supplier = get_supplier(
        db,
        supplier_id,
    )

    if not supplier:
        return None

    if "code" in data:
        existing = get_supplier_by_code(
            db,
            data["code"],
        )

        if existing and existing.id != supplier_id:
            return "code_exists"

    for key in [
        "name",
        "code",
        "contact_name",
        "phone",
        "address",
        "status",
    ]:
        if key in data:
            setattr(
                supplier,
                key,
                data[key],
            )

    db.commit()

    db.refresh(supplier)

    return supplier


def delete_supplier(
    db: Session,
    supplier_id: int,
):
    supplier = get_supplier(
        db,
        supplier_id,
    )

    if not supplier:
        return None

    db.delete(supplier)

    db.commit()

    return supplier
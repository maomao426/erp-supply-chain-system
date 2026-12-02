from sqlalchemy.orm import Session

from app.models.product import Product


def get_products(
    db: Session,
    page: int = 1,
    page_size: int = 10,
    keyword: str = "",
):
    query = db.query(Product)

    if keyword:
        query = query.filter(
            (Product.name.like(f"%{keyword}%"))
            | (Product.sku.like(f"%{keyword}%"))
        )

    total = query.count()

    items = (
        query
        .order_by(Product.id.desc())
        .offset((page - 1) * page_size)
        .limit(page_size)
        .all()
    )

    return {
        "total": total,
        "page": page,
        "page_size": page_size,
        "items": items,
    }


def get_product(
    db: Session,
    product_id: int,
):
    return (
        db.query(Product)
        .filter(Product.id == product_id)
        .first()
    )


def get_product_by_sku(
    db: Session,
    sku: str,
):
    return (
        db.query(Product)
        .filter(Product.sku == sku)
        .first()
    )


def create_product(
    db: Session,
    data,
):
    existing = get_product_by_sku(db, data.sku)

    if existing:
        return None

    product = Product(
        name=data.name,
        sku=data.sku,
        category_id=data.category_id,
        warehouse_id=data.warehouse_id,
        price=data.price,
        cost=data.cost,
        unit=data.unit,
        status=data.status,
        description=data.description,
    )

    db.add(product)
    db.commit()
    db.refresh(product)

    return product


def update_product(
    db: Session,
    product_id: int,
    data: dict,
):
    product = get_product(db, product_id)

    if not product:
        return None

    if "sku" in data:
        existing = get_product_by_sku(db, data["sku"])

        if existing and existing.id != product_id:
            return "sku_exists"

    for key in [
        "name",
        "sku",
        "category_id",
        "warehouse_id",
        "price",
        "cost",
        "unit",
        "status",
        "description",
    ]:
        if key in data:
            setattr(product, key, data[key])

    db.commit()
    db.refresh(product)

    return product


def delete_product(
    db: Session,
    product_id: int,
):
    product = get_product(db, product_id)

    if not product:
        return None

    db.delete(product)
    db.commit()

    return product

from sqlalchemy.orm import Session

from app.models.category import Category


def get_categories(
    db: Session,
    keyword: str = "",
):
    query = db.query(Category)

    if keyword:
        query = query.filter(
            (Category.name.like(f"%{keyword}%"))
            | (Category.code.like(f"%{keyword}%"))
        )

    return (
        query
        .order_by(Category.sort.asc(), Category.id.desc())
        .all()
    )


def get_category(
    db: Session,
    category_id: int,
):
    return (
        db.query(Category)
        .filter(Category.id == category_id)
        .first()
    )


def get_category_by_code(
    db: Session,
    code: str,
):
    return (
        db.query(Category)
        .filter(Category.code == code)
        .first()
    )


def create_category(
    db: Session,
    data,
):
    existing = get_category_by_code(db, data.code)

    if existing:
        return None

    category = Category(
        name=data.name,
        code=data.code,
        parent_id=data.parent_id,
        sort=data.sort,
        is_active=data.is_active,
        description=data.description,
    )

    db.add(category)
    db.commit()
    db.refresh(category)

    return category


def update_category(
    db: Session,
    category_id: int,
    data: dict,
):
    category = get_category(db, category_id)

    if not category:
        return None

    if "code" in data:
        existing = get_category_by_code(db, data["code"])

        if existing and existing.id != category_id:
            return "code_exists"

    for key in [
        "name",
        "code",
        "parent_id",
        "sort",
        "is_active",
        "description",
    ]:
        if key in data:
            setattr(category, key, data[key])

    db.commit()
    db.refresh(category)

    return category


def delete_category(
    db: Session,
    category_id: int,
):
    category = get_category(db, category_id)

    if not category:
        return None

    db.delete(category)
    db.commit()

    return category

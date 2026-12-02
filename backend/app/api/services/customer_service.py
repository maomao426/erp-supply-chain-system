from sqlalchemy.orm import Session

from app.models.customer import Customer



def get_customers(
    db: Session
):
    return (
        db.query(Customer)
        .order_by(Customer.id.desc())
        .all()
    )



def get_customer(
    db: Session,
    customer_id: int
):

    return (
        db.query(Customer)
        .filter(
            Customer.id == customer_id
        )
        .first()
    )



def create_customer(
    db: Session,
    name: str,
    code: str,
    contact_name: str,
    phone: str,
    address: str,
    level: str,
    status: str,
    user_id: int
):

    exists = (
        db.query(Customer)
        .filter(
            Customer.code == code
        )
        .first()
    )

    if exists:
        return None


    customer = Customer(
        name=name,
        code=code,
        contact_name=contact_name,
        phone=phone,
        address=address,
        level=level,
        status=status,
        user_id=user_id
    )


    db.add(customer)

    db.commit()

    db.refresh(customer)


    return customer



def update_customer(
    db: Session,
    customer_id: int,
    data: dict
):

    customer = get_customer(
        db,
        customer_id
    )

    if not customer:
        return None


    if "code" in data:

        exists = (
            db.query(Customer)
            .filter(
                Customer.code == data["code"],
                Customer.id != customer_id
            )
            .first()
        )

        if exists:
            return "code_exists"



    for key,value in data.items():

        setattr(
            customer,
            key,
            value
        )


    db.commit()

    db.refresh(customer)


    return customer



def delete_customer(
    db: Session,
    customer_id: int
):

    customer = get_customer(
        db,
        customer_id
    )

    if not customer:
        return None


    db.delete(customer)

    db.commit()


    return customer
    
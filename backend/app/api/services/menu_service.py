from sqlalchemy.orm import Session

from app.models.menu import Menu


def get_menus(
    db: Session
):

    return (
        db.query(Menu)
        .order_by(
            Menu.sort.asc(),
            Menu.id.asc()
        )
        .all()
    )



def get_menu(
    db: Session,
    menu_id:int
):

    return (
        db.query(Menu)
        .filter(
            Menu.id == menu_id
        )
        .first()
    )



def create_menu(
    db: Session,
    menu_data
):

    menu = Menu(
        **menu_data.model_dump()
    )


    db.add(menu)

    db.commit()

    db.refresh(menu)

    return menu



def update_menu(
    db:Session,
    menu_id:int,
    menu_data
):

    menu=get_menu(
        db,
        menu_id
    )


    if not menu:
        return None


    update_data = menu_data.model_dump(
        exclude_unset=True
    )


    for key,value in update_data.items():

        setattr(
            menu,
            key,
            value
        )


    db.commit()

    db.refresh(menu)

    return menu



def delete_menu(
    db:Session,
    menu_id:int
):

    menu=get_menu(
        db,
        menu_id
    )


    if not menu:
        return None


    db.delete(menu)

    db.commit()

    return menu
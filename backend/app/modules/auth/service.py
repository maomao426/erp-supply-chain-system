from sqlalchemy.orm import Session


from app.models.user import User


from app.modules.auth.security import (
    hash_password,
    verify_password
)




def create_user(
    db:Session,
    username:str,
    password:str,
    email:str
):


    exist_user = db.query(User).filter(
        User.username == username
    ).first()


    if exist_user:

        return {
            "message":"用户已存在"
        }



    user = User(

        username=username,

        password=hash_password(password),

        email=email

    )


    db.add(user)

    db.commit()

    db.refresh(user)



    return {

        "id":user.id,

        "username":user.username,

        "email":user.email

    }





def authenticate_user(
    db:Session,
    username:str,
    password:str
):


    user=db.query(User).filter(
        User.username==username
    ).first()



    if not user:

        return None



    if not verify_password(
        password,
        user.password
    ):

        return None



    return user
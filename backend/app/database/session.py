from sqlalchemy import create_engine

from sqlalchemy.orm import sessionmaker

from sqlalchemy.orm import DeclarativeBase


from app.config.settings import settings



engine = create_engine(
    settings.DATABASE_URL + "?charset=utf8mb4",
    echo=settings.DEBUG,
    pool_pre_ping=True
)



SessionLocal = sessionmaker(

    bind=engine,

    autoflush=False,

    autocommit=False

)



class Base(DeclarativeBase):

    pass



def get_session():

    db = SessionLocal()

    try:

        yield db

    finally:

        db.close()



async_session = SessionLocal
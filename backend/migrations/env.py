from logging.config import fileConfig


from sqlalchemy import engine_from_config

from sqlalchemy import pool

from app.models.user_role import UserRole
from alembic import context


import os

import sys



# ===============================
# 添加项目路径
# ===============================


BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)


sys.path.insert(
    0,
    BASE_DIR
)



# ===============================
# 导入项目配置
# ===============================


from app.config.settings import settings


from app.database.session import Base


from app.models.menu import Menu



# ===============================
# 强制加载所有模型
# ===============================


from app.models.user import User

from app.models.role import Role

from app.models.permission import Permission


from app.models.role_permission import RolePermission



# ===============================
# Alembic配置
# ===============================


config = context.config



config.set_main_option(

    "sqlalchemy.url",

    settings.DATABASE_URL

)



if config.config_file_name:

    fileConfig(
        config.config_file_name
    )



# ===============================
# ORM Metadata
# ===============================


target_metadata = Base.metadata





# ===============================
# 离线迁移
# ===============================


def run_migrations_offline():


    url = config.get_main_option(
        "sqlalchemy.url"
    )


    context.configure(

        url=url,

        target_metadata=target_metadata,

        literal_binds=True,

        dialect_opts={
            "paramstyle":"named"
        }

    )


    with context.begin_transaction():

        context.run_migrations()





# ===============================
# 在线迁移
# ===============================


def run_migrations_online():


    connectable = engine_from_config(

        config.get_section(
            config.config_ini_section
        ),

        prefix="sqlalchemy.",

        poolclass=pool.NullPool

    )



    with connectable.connect() as connection:


        context.configure(

            connection=connection,

            target_metadata=target_metadata

        )



        with context.begin_transaction():

            context.run_migrations()





if context.is_offline_mode():

    run_migrations_offline()


else:

    run_migrations_online()
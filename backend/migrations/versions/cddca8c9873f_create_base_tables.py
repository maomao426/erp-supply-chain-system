"""create base tables

Revision ID: cddca8c9873f
Revises: None
Create Date: 2026-08-06 20:00:37.001544

"""

from typing import Sequence, Union


from alembic import op

import sqlalchemy as sa



revision: str = "cddca8c9873f"


down_revision: Union[str, Sequence[str], None] = None


branch_labels = None


depends_on = None





def upgrade() -> None:



    op.create_table(

        "users",

        sa.Column(

            "id",

            sa.Integer(),

            primary_key=True

        ),


        sa.Column(

            "username",

            sa.String(50),

            nullable=False

        ),


        sa.Column(

            "password",

            sa.String(255),

            nullable=False

        ),


        sa.Column(

            "email",

            sa.String(100)

        ),


        sa.Column(

            "is_active",

            sa.Boolean(),

            default=True

        ),


        sa.Column(

            "created_time",

            sa.DateTime()

        )

    )



    op.create_table(

        "roles",

        sa.Column(

            "id",

            sa.Integer(),

            primary_key=True

        ),


        sa.Column(

            "name",

            sa.String(50),

            nullable=False

        ),


        sa.Column(

            "description",

            sa.String(255)

        )

    )



    op.create_table(

        "permissions",

        sa.Column(

            "id",

            sa.Integer(),

            primary_key=True

        ),


        sa.Column(

            "name",

            sa.String(50),

            nullable=False

        ),


        sa.Column(

            "code",

            sa.String(100)

        )

    )





def downgrade() -> None:


    op.drop_table(
        "permissions"
    )


    op.drop_table(
        "roles"
    )


    op.drop_table(
        "users"
    )
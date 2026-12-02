"""create menus table

Revision ID: cee91e22129b
Revises: fe55d66e08f2
Create Date: 2026-08-14 16:48:05.375488

"""


from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "cee91e22129b"

down_revision: Union[str, Sequence[str], None] = "fe55d66e08f2"

branch_labels = None

depends_on = None


def upgrade() -> None:

    op.create_table(
        "menus",

        sa.Column(
            "id",
            sa.Integer(),
            nullable=False
        ),

        sa.Column(
            "name",
            sa.String(length=50),
            nullable=False
        ),

        sa.Column(
            "path",
            sa.String(length=100),
            nullable=False
        ),

        sa.Column(
            "component",
            sa.String(length=100),
            nullable=True
        ),

        sa.Column(
            "parent_id",
            sa.Integer(),
            nullable=True,
            server_default="0"
        ),

        sa.Column(
            "icon",
            sa.String(length=50),
            nullable=True
        ),

        sa.Column(
            "sort",
            sa.Integer(),
            nullable=True,
            server_default="0"
        ),

        sa.Column(
            "permission_code",
            sa.String(length=100),
            nullable=True
        ),

        sa.Column(
            "is_active",
            sa.Boolean(),
            nullable=True,
            server_default="1"
        ),

        sa.Column(
            "created_time",
            sa.DateTime(),
            nullable=True
        ),

        sa.PrimaryKeyConstraint("id")
    )


    op.create_index(
        "ix_menus_id",
        "menus",
        ["id"]
    )



def downgrade() -> None:

    op.drop_index(
        "ix_menus_id",
        table_name="menus"
    )

    op.drop_table(
        "menus"
    )
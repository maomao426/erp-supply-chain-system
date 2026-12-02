"""add user_id to sales

Revision ID: 4e0d07baa48b
Revises: 7a476f334cb2
Create Date: 2026-08-17 15:24:33.881411

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "4e0d07baa48b"

down_revision: Union[str, Sequence[str], None] = "7a476f334cb2"

branch_labels = None

depends_on = None


def upgrade() -> None:

    op.add_column(
        "sales",
        sa.Column(
            "user_id",
            sa.Integer(),
            nullable=True
        )
    )

    op.create_index(
        "ix_sales_user_id",
        "sales",
        ["user_id"]
    )


def downgrade() -> None:

    pass
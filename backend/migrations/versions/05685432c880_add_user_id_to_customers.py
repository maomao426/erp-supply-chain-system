"""add user_id to customers

Revision ID: 05685432c880
Revises: 5fc8b45afc57
Create Date: 2026-08-18 13:22:07.118970

"""

from typing import Sequence, Union


from alembic import op

import sqlalchemy as sa



revision: str = '05685432c880'

down_revision: Union[str, Sequence[str], None] = '5fc8b45afc57'

branch_labels = None

depends_on = None



def upgrade() -> None:

    op.add_column(
        "customers",
        sa.Column(
            "user_id",
            sa.Integer(),
            nullable=True
        )
    )

    op.create_index(
        "ix_customers_user_id",
        "customers",
        ["user_id"]
    )


def downgrade() -> None:

    op.drop_index(
        "ix_customers_user_id",
        table_name="customers"
    )

    op.drop_column(
        "customers",
        "user_id"
    )
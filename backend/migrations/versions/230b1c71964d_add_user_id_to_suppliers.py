"""add user_id to suppliers

Revision ID: 230b1c71964d
Revises: 05685432c880
Create Date: 2026-08-18 14:05:14.573713

"""

from typing import Sequence, Union


from alembic import op

import sqlalchemy as sa



revision: str = '230b1c71964d'

down_revision: Union[str, Sequence[str], None] = '05685432c880'

branch_labels = None

depends_on = None



def upgrade() -> None:

    op.add_column(
        "suppliers",
        sa.Column(
            "user_id",
            sa.Integer(),
            nullable=True
        )
    )

    op.create_index(
        "ix_suppliers_user_id",
        "suppliers",
        ["user_id"]
    )

def downgrade() -> None:

    op.drop_index(
        "ix_suppliers_user_id",
        table_name="suppliers"
    )

    op.drop_column(
        "suppliers",
        "user_id"
    )
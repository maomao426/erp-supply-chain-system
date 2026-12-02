"""add user_id to inventories

Revision ID: 5fc8b45afc57
Revises: f248a525bd6f
Create Date: 2026-08-18 13:15:12.461905

"""

from typing import Sequence, Union


from alembic import op

import sqlalchemy as sa



revision: str = '5fc8b45afc57'

down_revision: Union[str, Sequence[str], None] = 'f248a525bd6f'

branch_labels = None

depends_on = None



def upgrade() -> None:

    op.add_column(
        "inventories",
        sa.Column(
            "user_id",
            sa.Integer(),
            nullable=True
        )
    )

    op.create_index(
        "ix_inventories_user_id",
        "inventories",
        ["user_id"]
    )


def downgrade() -> None:

    op.drop_index(
        "ix_inventories_user_id",
        table_name="inventories"
    )

    op.drop_column(
        "inventories",
        "user_id"
    )
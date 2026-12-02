"""add user_id to purchases

Revision ID: f248a525bd6f
Revises: dec30f6cc0fb
Create Date: 2026-08-17 21:36:18.546264

"""

from typing import Sequence, Union


from alembic import op

import sqlalchemy as sa



revision: str = 'f248a525bd6f'

down_revision: Union[str, Sequence[str], None] = 'dec30f6cc0fb'

branch_labels = None

depends_on = None



def upgrade() -> None:

    op.add_column(
        "purchases",
        sa.Column(
            "user_id",
            sa.Integer(),
            nullable=True
        )
    )

    op.create_index(
        "ix_purchases_user_id",
        "purchases",
        ["user_id"]
    )


def downgrade() -> None:

    op.drop_index(
        "ix_purchases_user_id",
        table_name="purchases"
    )

    op.drop_column(
        "purchases",
        "user_id"
    )
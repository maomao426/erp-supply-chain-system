"""add department_id to users

Revision ID: dec30f6cc0fb
Revises: 4e0d07baa48b
Create Date: 2026-08-17 15:41:26.236686

"""

from typing import Sequence, Union


from alembic import op

import sqlalchemy as sa



revision: str = 'dec30f6cc0fb'

down_revision: Union[str, Sequence[str], None] = '4e0d07baa48b'

branch_labels = None

depends_on = None



def upgrade() -> None:

    op.add_column(
        "users",
        sa.Column(
            "department_id",
            sa.Integer(),
            nullable=True
        )
    )

    op.create_index(
        "ix_users_department_id",
        "users",
        ["department_id"]
    )


def downgrade() -> None:

    pass
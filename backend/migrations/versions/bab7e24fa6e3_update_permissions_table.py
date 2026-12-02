"""update permissions table

Revision ID: bab7e24fa6e3
Revises: a341dc086113
Create Date: 2026-08-12 20:11:44.716300

"""

from typing import Sequence, Union


from alembic import op

import sqlalchemy as sa



revision: str = 'bab7e24fa6e3'

down_revision: Union[str, Sequence[str], None] = 'a341dc086113'

branch_labels = None

depends_on = None



def upgrade() -> None:

    op.alter_column(
        "permissions",
        "name",
        existing_type=sa.String(length=50),
        type_=sa.String(length=100),
        existing_nullable=False,
    )

    op.alter_column(
        "permissions",
        "code",
        existing_type=sa.String(length=100),
        type_=sa.String(length=100),
        existing_nullable=True,
        nullable=False,
    )

    op.add_column(
        "permissions",
        sa.Column(
            "description",
            sa.String(length=255),
            nullable=True,
        ),
    )

    op.add_column(
        "permissions",
        sa.Column(
            "is_active",
            sa.Boolean(),
            nullable=False,
            server_default=sa.text("1"),
        ),
    )

    op.add_column(
        "permissions",
        sa.Column(
            "created_time",
            sa.DateTime(),
            nullable=True,
        ),
    )


def downgrade() -> None:

    op.drop_column(
        "permissions",
        "created_time",
    )

    op.drop_column(
        "permissions",
        "is_active",
    )

    op.drop_column(
        "permissions",
        "description",
    )

    op.alter_column(
        "permissions",
        "code",
        existing_type=sa.String(length=100),
        nullable=True,
    )

    op.alter_column(
        "permissions",
        "name",
        existing_type=sa.String(length=100),
        type_=sa.String(length=50),
        existing_nullable=False,
    )
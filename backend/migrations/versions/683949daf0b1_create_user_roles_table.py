"""create user roles table

Revision ID: 683949daf0b1
Revises: bab7e24fa6e3
Create Date: 2026-08-12 20:50:39.452762

"""

from typing import Sequence, Union


from alembic import op

import sqlalchemy as sa



revision: str = '683949daf0b1'

down_revision: Union[str, Sequence[str], None] = 'bab7e24fa6e3'

branch_labels = None

depends_on = None



def upgrade() -> None:

    op.create_table(
        "user_roles",

        sa.Column(
            "id",
            sa.Integer(),
            primary_key=True,
            autoincrement=True,
        ),

        sa.Column(
            "user_id",
            sa.Integer(),
            nullable=False,
        ),

        sa.Column(
            "role_id",
            sa.Integer(),
            nullable=False,
        ),

        sa.Column(
            "created_time",
            sa.DateTime(),
            nullable=True,
        ),

        sa.ForeignKeyConstraint(
            ["user_id"],
            ["users.id"],
        ),

        sa.ForeignKeyConstraint(
            ["role_id"],
            ["roles.id"],
        ),
    )


def downgrade() -> None:

    op.drop_table("user_roles")
"""create role permissions table"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "fe55d66e08f2"

down_revision: Union[str, Sequence[str], None] = "683949daf0b1"

branch_labels = None
depends_on = None


def upgrade() -> None:

    op.create_table(
        "role_permissions",

        sa.Column(
            "id",
            sa.Integer(),
            primary_key=True,
            autoincrement=True,
        ),

        sa.Column(
            "role_id",
            sa.Integer(),
            nullable=False,
        ),

        sa.Column(
            "permission_id",
            sa.Integer(),
            nullable=False,
        ),

        sa.Column(
            "created_time",
            sa.DateTime(),
            nullable=True,
        ),

        sa.ForeignKeyConstraint(
            ["role_id"],
            ["roles.id"],
        ),

        sa.ForeignKeyConstraint(
            ["permission_id"],
            ["permissions.id"],
        ),

        sa.UniqueConstraint(
            "role_id",
            "permission_id",
            name="uq_role_permission",
        ),
    )


def downgrade() -> None:

    op.drop_table("role_permissions")

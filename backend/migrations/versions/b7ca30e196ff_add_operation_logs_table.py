"""add operation logs table

Revision ID: b7ca30e196ff
Revises: 2fe707b18f1c
Create Date: 2026-08-17 14:52:37.585813

"""



from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "b7ca30e196ff"

down_revision: Union[str, Sequence[str], None] = "2fe707b18f1c"

branch_labels = None

depends_on = None


def upgrade() -> None:

    op.create_table(
        "operation_logs",

        sa.Column(
            "id",
            sa.Integer(),
            nullable=False
        ),

        sa.Column(
            "user_id",
            sa.Integer(),
            nullable=True
        ),

        sa.Column(
            "username",
            sa.String(length=50),
            nullable=False
        ),

        sa.Column(
            "module",
            sa.String(length=50),
            nullable=False
        ),

        sa.Column(
            "operation",
            sa.String(length=100),
            nullable=False
        ),

        sa.Column(
            "method",
            sa.String(length=20),
            nullable=False
        ),

        sa.Column(
            "url",
            sa.String(length=200),
            nullable=False
        ),

        sa.Column(
            "ip",
            sa.String(length=50),
            nullable=True
        ),

        sa.Column(
            "created_time",
            sa.DateTime(),
            nullable=False
        ),

        sa.PrimaryKeyConstraint(
            "id"
        )
    )


    op.create_index(
        "ix_operation_logs_id",
        "operation_logs",
        ["id"],
        unique=False
    )



def downgrade() -> None:

    op.drop_index(
        "ix_operation_logs_id",
        table_name="operation_logs"
    )

    op.drop_table(
        "operation_logs"
    )
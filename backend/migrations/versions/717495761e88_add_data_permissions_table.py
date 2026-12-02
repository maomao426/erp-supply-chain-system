"""add data permissions table

Revision ID: 717495761e88
Revises: b7ca30e196ff
Create Date: 2026-08-17 15:14:05.908781

"""



from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = "717495761e88"

down_revision: Union[str, Sequence[str], None] = "2fe707b18f1c"

branch_labels = None

depends_on = None


def upgrade() -> None:

    op.create_table(
        "data_permissions",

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
            "role_id",
            sa.Integer(),
            nullable=True
        ),

        sa.Column(
            "scope_type",
            sa.String(length=50),
            nullable=False
        ),

        sa.Column(
            "department_id",
            sa.Integer(),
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
        op.f(
            "ix_data_permissions_id"
        ),
        "data_permissions",
        ["id"],
        unique=False
    )



def downgrade() -> None:

    op.drop_index(
        op.f(
            "ix_data_permissions_id"
        ),
        table_name="data_permissions"
    )


    op.drop_table(
        "data_permissions"
    )
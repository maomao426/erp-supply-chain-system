"""create suppliers table

Revision ID: 23ffee85d20d
Revises: e415e6207776
Create Date: 2026-08-16 15:48:30.296089

"""



from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = "23ffee85d20d"

down_revision: Union[str, Sequence[str], None] = "e415e6207776"

branch_labels = None

depends_on = None


def upgrade() -> None:
    op.create_table(
        "suppliers",

        sa.Column(
            "id",
            sa.Integer(),
            nullable=False,
        ),

        sa.Column(
            "name",
            sa.String(length=100),
            nullable=False,
        ),

        sa.Column(
            "code",
            sa.String(length=50),
            nullable=False,
        ),

        sa.Column(
            "contact_name",
            sa.String(length=50),
            nullable=True,
        ),

        sa.Column(
            "phone",
            sa.String(length=30),
            nullable=True,
        ),

        sa.Column(
            "address",
            sa.String(length=200),
            nullable=True,
        ),

        sa.Column(
            "status",
            sa.String(length=20),
            nullable=False,
        ),

        sa.Column(
            "created_time",
            sa.DateTime(),
            nullable=False,
        ),

        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint(
            "code",
            name="uq_suppliers_code",
        ),
    )

    op.create_index(
        "ix_suppliers_id",
        "suppliers",
        ["id"],
    )

    op.create_index(
        "ix_suppliers_code",
        "suppliers",
        ["code"],
        unique=True,
    )


def downgrade() -> None:
    op.drop_index(
        "ix_suppliers_code",
        table_name="suppliers",
    )

    op.drop_index(
        "ix_suppliers_id",
        table_name="suppliers",
    )

    op.drop_table("suppliers")
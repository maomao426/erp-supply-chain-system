"""create customers table

Revision ID: 2fe707b18f1c
Revises: 23ffee85d20d
Create Date: 2026-08-16 16:54:44.109590

"""


from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = "2fe707b18f1c"

down_revision: Union[str, None] = "23ffee85d20d"

branch_labels: Union[str, Sequence[str], None] = None

depends_on: Union[str, Sequence[str], None] = None



def upgrade() -> None:

    op.create_table(
        "customers",

        sa.Column(
            "id",
            sa.Integer(),
            nullable=False
        ),

        sa.Column(
            "name",
            sa.String(length=100),
            nullable=False
        ),

        sa.Column(
            "code",
            sa.String(length=50),
            nullable=False
        ),

        sa.Column(
            "contact_name",
            sa.String(length=50),
            nullable=True
        ),

        sa.Column(
            "phone",
            sa.String(length=30),
            nullable=True
        ),

        sa.Column(
            "address",
            sa.String(length=200),
            nullable=True
        ),

        sa.Column(
            "level",
            sa.String(length=20),
            nullable=False
        ),

        sa.Column(
            "status",
            sa.String(length=20),
            nullable=False
        ),

        sa.Column(
            "created_time",
            sa.DateTime(),
            nullable=False
        ),

        sa.PrimaryKeyConstraint(
            "id"
        ),

        sa.UniqueConstraint(
            "code",
            name="uq_customers_code"
        )
    )


    op.create_index(
        "ix_customers_id",
        "customers",
        ["id"]
    )


    op.create_index(
        "ix_customers_code",
        "customers",
        ["code"]
    )



def downgrade() -> None:

    op.drop_index(
        "ix_customers_code",
        table_name="customers"
    )


    op.drop_index(
        "ix_customers_id",
        table_name="customers"
    )


    op.drop_table(
        "customers"
    )
"""create inventory table

Revision ID: e415e6207776
Revises: cee91e22129b
Create Date: 2026-08-15 16:17:05.134343

"""

from typing import Sequence, Union


from alembic import op

import sqlalchemy as sa



revision: str = 'e415e6207776'

down_revision: Union[str, Sequence[str], None] = 'cee91e22129b'

branch_labels = None

depends_on = None



def upgrade() -> None:

    op.create_table(
        'inventories',

        sa.Column(
            'id',
            sa.Integer(),
            nullable=False
        ),

        sa.Column(
            'product_name',
            sa.String(length=100),
            nullable=False
        ),

        sa.Column(
            'sku',
            sa.String(length=50),
            nullable=False
        ),

        sa.Column(
            'quantity',
            sa.Integer(),
            nullable=False
        ),

        sa.Column(
            'warehouse',
            sa.String(length=100),
            nullable=False
        ),

        sa.Column(
            'status',
            sa.String(length=20),
            nullable=False
        ),

        sa.Column(
            'created_time',
            sa.DateTime(),
            nullable=False
        ),

        sa.PrimaryKeyConstraint('id')
    )


    op.create_index(
        'ix_inventories_id',
        'inventories',
        ['id']
    )


    op.create_index(
        'ix_inventories_sku',
        'inventories',
        ['sku'],
        unique=True
    )



def downgrade() -> None:

    op.drop_index(
        'ix_inventories_sku',
        table_name='inventories'
    )

    op.drop_index(
        'ix_inventories_id',
        table_name='inventories'
    )

    op.drop_table(
        'inventories'
    )
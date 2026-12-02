"""merge operation logs and data permissions

Revision ID: 7a476f334cb2
Revises: ('b7ca30e196ff', '717495761e88')
Create Date: 2026-08-17 15:15:29.778792

"""

from typing import Sequence, Union


from alembic import op

import sqlalchemy as sa



revision: str = '7a476f334cb2'

down_revision: Union[str, Sequence[str], None] = ('b7ca30e196ff', '717495761e88')

branch_labels = None

depends_on = None



def upgrade() -> None:

    pass



def downgrade() -> None:

    pass
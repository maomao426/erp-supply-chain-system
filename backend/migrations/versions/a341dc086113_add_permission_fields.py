"""add permission fields

Revision ID: a341dc086113
Revises: 506676d6053f
Create Date: 2026-08-12 20:07:41.970914

"""

from typing import Sequence, Union


from alembic import op

import sqlalchemy as sa



revision: str = 'a341dc086113'

down_revision: Union[str, Sequence[str], None] = '506676d6053f'

branch_labels = None

depends_on = None



def upgrade() -> None:

    pass



def downgrade() -> None:

    pass
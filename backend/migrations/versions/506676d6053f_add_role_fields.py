"""add role fields

Revision ID: 506676d6053f
Revises: cddca8c9873f
Create Date: 2026-08-12
"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "506676d6053f"

down_revision: Union[str, Sequence[str], None] = "cddca8c9873f"

branch_labels = None

depends_on = None


def upgrade() -> None:

    # 1. 增加角色编码
    op.add_column(
        "roles",
        sa.Column(
            "code",
            sa.String(length=50),
            nullable=True
        )
    )

    # 2. 增加角色启用状态
    op.add_column(
        "roles",
        sa.Column(
            "is_active",
            sa.Boolean(),
            nullable=False,
            server_default=sa.text("1")
        )
    )

    # 3. 增加创建时间
    op.add_column(
        "roles",
        sa.Column(
            "created_time",
            sa.DateTime(),
            nullable=True
        )
    )

    # 4. 当前 roles 表为空，因此暂时没有历史数据需要处理
    #    将 code 设置为非空
    op.alter_column(
        "roles",
        "code",
        existing_type=sa.String(length=50),
        nullable=False
    )

    # 5. code 唯一
    op.create_unique_constraint(
        "uq_roles_code",
        "roles",
        ["code"]
    )


def downgrade() -> None:

    op.drop_constraint(
        "uq_roles_code",
        "roles",
        type_="unique"
    )

    op.drop_column(
        "roles",
        "created_time"
    )

    op.drop_column(
        "roles",
        "is_active"
    )

    op.drop_column(
        "roles",
        "code"
    )
"""Add order created_at

Revision ID: a3c1f5d4b8e2
Revises: 6dd6f2c98711
Create Date: 2026-04-15 23:40:00.000000

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = "a3c1f5d4b8e2"
down_revision: Union[str, Sequence[str], None] = "6dd6f2c98711"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column(
        "pedidos",
        sa.Column(
            "data_criacao",
            sa.DateTime(),
            nullable=True,
        ),
    )


def downgrade() -> None:
    op.drop_column("pedidos", "data_criacao")

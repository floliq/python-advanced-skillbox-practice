"""merge with patronomic

Revision ID: 25032ad17481
Revises: 15850dc7022c, d7caed64318b
Create Date: 2026-01-06 17:17:17.457772

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = "25032ad17481"
down_revision: Union[str, Sequence[str], None] = ("15850dc7022c", "d7caed64318b")
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass

from sqlalchemy import DateTime
from sqlalchemy.orm import Mapped

from datetime import datetime,timezone

from sqlalchemy import Integer
from sqlalchemy.orm import mapped_column

from app.core.base import Base


class BaseModel(Base):
    __abstract__ = True

    # ==========================
    # Identity
    # ==========================

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    # ==========================
    # Audit
    # ==========================

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc)
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc)
    )
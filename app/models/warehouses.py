from datetime import datetime
from typing import List

from sqlalchemy import func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base


class Warehouses(Base):
    __tablename__ = "warehouses"

    name: Mapped[str] = mapped_column(nullable=False)
    address: Mapped[str] = mapped_column(nullable=False)
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())

    batch_warehouses: Mapped[List["BatchWarehouse"]] = relationship(
        "BatchWarehouse",
        back_populates="warehouse",
        cascade="all, delete, delete-orphan",
    )

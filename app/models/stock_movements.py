from datetime import datetime
from enum import Enum

from sqlalchemy import ForeignKey, DateTime, Enum as SAEnum
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base


class MovementTypeEnum(Enum):
    IN = "IN"
    OUT = "OUT"


class StockMovements(Base):
    __tablename__ = "stock_movements"

    batch_id: Mapped[int] = mapped_column(ForeignKey('product_batches.id'))
    movement_type: Mapped[str] = mapped_column(
        SAEnum(MovementTypeEnum, name="movement_type", create_type=True),
        default=MovementTypeEnum.IN,
    )
    quantity: Mapped[int] = mapped_column(default=0, nullable=False)
    movement_date: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    performed_by: Mapped[int] = mapped_column(
        ForeignKey('users.id'), nullable=False
    )

    batch: Mapped["ProductBatch"] = relationship(
        "ProductBatch",
        back_populates="stock_movements",
    )
    user: Mapped["User"] = relationship(
        "User",
        back_populates="stock_movements"
    )
    comment: Mapped[str] = mapped_column(nullable=True)

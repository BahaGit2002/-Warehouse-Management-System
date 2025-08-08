from datetime import datetime
from enum import Enum
from typing import List

from sqlalchemy import func, Enum as SAENum
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base


class UnitEnum(Enum):
    PIECE = "шт"
    KILOGRAM = "кг"
    METER = "м"
    LITER = "л"


class Product(Base):
    __tablename__ = "products"

    sku: Mapped[str] = mapped_column(unique=True, nullable=False)
    name: Mapped[str] = mapped_column(nullable=False)
    description: Mapped[str] = mapped_column(nullable=True)
    unit: Mapped[UnitEnum] = mapped_column(
        SAENum(UnitEnum, name="unit_enum", create_type=True),
        nullable=False,
        default=UnitEnum.PIECE,
    )
    created: Mapped[datetime] = mapped_column(server_default=func.now())

    batches: Mapped[List["ProductBatch"]] = relationship(
        "ProductBatch",
        back_populates="product",
        cascade="all, delete, delete-orphan",
    )

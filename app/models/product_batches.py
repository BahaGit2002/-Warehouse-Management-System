from datetime import date, datetime
from typing import List

from sqlalchemy import ForeignKey, Date, func
from sqlalchemy.orm import Mapped, relationship, mapped_column

from app.models.base import Base


class ProductBatch(Base):
    __tablename__ = "product_batches"

    product_id: Mapped[int] = mapped_column(ForeignKey("products.id"))

    batch_number: Mapped[str] = mapped_column(nullable=False)
    quantity: Mapped[int] = mapped_column(default=0)
    quantity_left: Mapped[int] = mapped_column(default=0, nullable=False)
    received_date: Mapped[date] = mapped_column(Date, nullable=False)
    expiration_date: Mapped[date] = mapped_column(Date, nullable=True)
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())

    stock_movements: Mapped[List["StockMovements"]] = relationship(
        "StockMovements",
        back_populates="batch",
        cascade="all, delete, delete-orphan",
    )
    batch_warehouses: Mapped[List["BatchWarehouse"]] = relationship(
        "BatchWarehouse",
        back_populates="batch",
        cascade="all, delete, delete-orphan",
    )
    product: Mapped["Product"] = relationship(
        "Product",
        back_populates="batches"
    )

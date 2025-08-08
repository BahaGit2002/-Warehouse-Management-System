from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base


class BatchWarehouse(Base):
    __tablename__ = "batch_warehouses"

    batch_id: Mapped[int] = mapped_column(
        ForeignKey('product_batches.id'), nullable=False
    )
    warehouse_id: Mapped[int] = mapped_column(ForeignKey('warehouses.id'))
    quantity: Mapped[int] = mapped_column(default=0, nullable=False)

    batch: Mapped["ProductBatch"] = relationship(
        "ProductBatch",
        back_populates="batch_warehouses",
    )
    warehouse: Mapped["Warehouses"] = relationship(
        "Warehouses",
        back_populates="batch_warehouses",
    )

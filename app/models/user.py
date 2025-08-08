from datetime import datetime
from typing import List

from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import func, Enum as SAEnum

from enum import Enum
from app.models.base import Base


class RoleEnum(Enum):
    ADMIN = "admin"
    OPERATOR = "operator"
    USER = "user"


class User(Base):
    __tablename__ = "users"

    username: Mapped[str] = mapped_column(unique=True, nullable=False)
    email: Mapped[str] = mapped_column(unique=True, nullable=False)
    hashed_password: Mapped[str] = mapped_column(nullable=False)
    full_name: Mapped[str] = mapped_column(nullable=False)
    is_active: Mapped[bool] = mapped_column(default=False, nullable=False)
    roles: Mapped[RoleEnum] = mapped_column(
        SAEnum(RoleEnum, name="role_enum", create_type=True),
        nullable=False,
        default=RoleEnum.USER,
    )
    stock_movements: Mapped[List["StockMovements"]] = relationship(
        "StockMovements",
        back_populates="user",
        cascade="all, delete, delete-orphan",
    )
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())

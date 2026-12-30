from decimal import Decimal

from sqlalchemy import Numeric, String
from sqlalchemy.orm import Mapped, mapped_column

from rentease.db.base import Base


class Property(Base):
    __tablename__ = "properties"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(100))
    address: Mapped[str] = mapped_column(String(255))
    monthly_rent: Mapped[Decimal] = mapped_column(Numeric(10, 2))
    bedrooms: Mapped[int]
    is_available: Mapped[bool] = mapped_column(default=True)
    
    
# CHG: CHG-NEWPROJECT-2026-001
# LLD: GLOBAL
# AUTHOR: EnsoMirai+ Agent
# DATE: 2026-01-30
# NOTES: SQLAlchemy model for order_items table
# PII: None

from sqlalchemy import (
    Column,
    Integer,
    String,
    DateTime,
    Boolean,
    Text,
    Numeric,
    BigInteger,
    LargeBinary,
    ForeignKey,
    CheckConstraint,
)
from datetime import datetime
from . import Base


class OrderItemModel(Base):
    """SQLAlchemy model for order_items table with CHG compliance"""

    __tablename__ = "order_items"
    id = Column(String, nullable=False)
    order_id = Column(String, nullable=False)
    product_id = Column(String, nullable=False)
    quantity = Column(Integer, nullable=False, default=1)
    unit_price_cents = Column(BigInteger, nullable=False)
    total_price_cents = Column(BigInteger, nullable=False)

    def __repr__(self):
        return f"<{self.__class__.__name__}(id={self.id})>"

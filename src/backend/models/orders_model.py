# CHG: CHG-NEWPROJECT-2026-001
# LLD: GLOBAL
# AUTHOR: EnsoMirai+ Agent
# DATE: 2026-01-30
# NOTES: SQLAlchemy model for orders table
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


class OrderModel(Base):
    """SQLAlchemy model for orders table with CHG compliance"""

    __tablename__ = "orders"
    id = Column(String, nullable=False)
    tenant_id = Column(String, nullable=False)
    customer_id = Column(String, nullable=False)
    status = Column(String, nullable=False, default="PENDING")
    total_amount_cents = Column(BigInteger, nullable=False)
    currency = Column(String, nullable=False, default="USD")
    payment_intent_id = Column(String)
    idempotency_key = Column(String, nullable=False, unique=True)
    created_at = Column(DateTime, nullable=False, default=datetime.utcnow)
    updated_at = Column(DateTime, nullable=False, default=datetime.utcnow)

    def __repr__(self):
        return f"<{self.__class__.__name__}(id={self.id})>"

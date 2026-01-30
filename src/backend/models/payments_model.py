# CHG: CHG-NEWPROJECT-2026-001
# LLD: GLOBAL
# AUTHOR: EnsoMirai+ Agent
# DATE: 2026-01-30
# NOTES: SQLAlchemy model for payments table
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


class PaymentModel(Base):
    """SQLAlchemy model for payments table with CHG compliance"""

    __tablename__ = "payments"
    id = Column(String, nullable=False)
    tenant_id = Column(String, nullable=False)
    order_id = Column(String, nullable=False)
    payment_intent_id = Column(String, nullable=False, unique=True)
    status = Column(String, nullable=False, default="INITIATED")
    amount_cents = Column(BigInteger, nullable=False)
    currency = Column(String, nullable=False)
    processed_at = Column(DateTime)
    created_at = Column(DateTime, nullable=False, default=datetime.utcnow)

    def __repr__(self):
        return f"<{self.__class__.__name__}(id={self.id})>"

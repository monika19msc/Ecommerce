# CHG: CHG-NEWPROJECT-2026-001
# LLD: GLOBAL
# AUTHOR: EnsoMirai+ Agent
# DATE: 2026-01-30
# NOTES: SQLAlchemy model for subscriptions table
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


class UbCriptionModel(Base):
    """SQLAlchemy model for subscriptions table with CHG compliance"""

    __tablename__ = "subscriptions"
    id = Column(String, nullable=False)
    tenant_id = Column(String, nullable=False)
    user_id = Column(String, nullable=False)
    plan_id = Column(String, nullable=False)
    stripe_sub_id = Column(String, nullable=False, unique=True)
    status = Column(String, nullable=False, default="ACTIVE")
    current_period_start = Column(DateTime, nullable=False)
    current_period_end = Column(DateTime, nullable=False)
    created_at = Column(DateTime, nullable=False, default=datetime.utcnow)
    updated_at = Column(DateTime, nullable=False, default=datetime.utcnow)

    def __repr__(self):
        return f"<{self.__class__.__name__}(id={self.id})>"

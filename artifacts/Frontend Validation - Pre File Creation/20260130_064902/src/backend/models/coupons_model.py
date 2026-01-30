# CHG: CHG-NEWPROJECT-2026-001
# LLD: GLOBAL
# AUTHOR: EnsoMirai+ Agent
# DATE: 2026-01-30
# NOTES: SQLAlchemy model for coupons table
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


class CouponModel(Base):
    """SQLAlchemy model for coupons table with CHG compliance"""

    __tablename__ = "coupons"
    code = Column(String, nullable=False)
    tenant_id = Column(String, nullable=False)
    discount_type = Column(String, nullable=False)
    discount_value = Column(Integer, nullable=False)
    max_uses = Column(Integer, nullable=False)
    used_count = Column(Integer, nullable=False, default=0)
    valid_from = Column(DateTime, nullable=False)
    valid_until = Column(DateTime, nullable=False)
    created_at = Column(DateTime, nullable=False, default=datetime.utcnow)

    def __repr__(self):
        return f"<{self.__class__.__name__}(id={self.id})>"

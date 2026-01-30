# CHG: CHG-NEWPROJECT-2026-001
# LLD: GLOBAL
# AUTHOR: EnsoMirai+ Agent
# DATE: 2026-01-30
# NOTES: SQLAlchemy model for carts table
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


class CartModel(Base):
    """SQLAlchemy model for carts table with CHG compliance"""

    __tablename__ = "carts"
    id = Column(String, nullable=False)
    tenant_id = Column(String, nullable=False)
    session_id = Column(String, nullable=False, unique=True)
    customer_id = Column(String)
    last_updated_at = Column(DateTime, nullable=False, default=datetime.utcnow)

    def __repr__(self):
        return f"<{self.__class__.__name__}(id={self.id})>"

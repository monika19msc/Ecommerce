# CHG: CHG-NEWPROJECT-2026-001
# LLD: GLOBAL
# AUTHOR: EnsoMirai+ Agent
# DATE: 2026-01-30
# NOTES: SQLAlchemy model for products table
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


class ProductModel(Base):
    """SQLAlchemy model for products table with CHG compliance"""

    __tablename__ = "products"
    id = Column(String, nullable=False)
    tenant_id = Column(String, nullable=False)
    sku = Column(String, nullable=False, unique=True)
    name = Column(String, nullable=False)
    description = Column(Text)
    price_cents = Column(BigInteger, nullable=False)
    currency = Column(String, nullable=False, default='USD')
    attributes = Column(String, nullable=False, default='{}'::jsonb')
    category_id = Column(String, nullable=False)
    is_active = Column(Boolean, nullable=False, default=True)
    created_at = Column(DateTime, nullable=False, default=datetime.utcnow)
    updated_at = Column(DateTime, nullable=False, default=datetime.utcnow)

    def __repr__(self):
        return f"<{self.__class__.__name__}(id={self.id})>"

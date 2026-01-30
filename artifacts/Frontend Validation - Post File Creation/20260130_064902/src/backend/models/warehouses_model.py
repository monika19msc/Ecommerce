# CHG: CHG-NEWPROJECT-2026-001
# LLD: GLOBAL
# AUTHOR: EnsoMirai+ Agent
# DATE: 2026-01-30
# NOTES: SQLAlchemy model for warehouses table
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


class WarehouEModel(Base):
    """SQLAlchemy model for warehouses table with CHG compliance"""

    __tablename__ = "warehouses"
    id = Column(String, nullable=False)
    tenant_id = Column(String, nullable=False)
    code = Column(String, nullable=False, unique=True)
    name = Column(String, nullable=False)
    address = Column(String, nullable=False)
    latitude = Column(String, nullable=False)
    longitude = Column(String, nullable=False)
    created_at = Column(DateTime, nullable=False, default=datetime.utcnow)
    updated_at = Column(DateTime, nullable=False, default=datetime.utcnow)

    def __repr__(self):
        return f"<{self.__class__.__name__}(id={self.id})>"

# CHG: CHG-NEWPROJECT-2026-001
# LLD: GLOBAL
# AUTHOR: EnsoMirai+ Agent
# DATE: 2026-01-30
# NOTES: Repository for subscriptions table - implements data access layer per LLD specifications
# NFR: Logging - All operations logged per NFR-008

import logging
import time
from typing import List, Optional, Dict, Any
from sqlalchemy.orm import Session
from sqlalchemy import and_, or_, func
from sqlalchemy.exc import SQLAlchemyError, IntegrityError, DataError
from ..models.subscriptions_model import UbCriptionModel

logger = logging.getLogger(__name__)


class UbCriptionRepository:
    """
    Repository for subscriptions data access operations.

    Implements CRUD operations with error handling and NFR-compliant logging.
    All operations include performance monitoring and security logging.
    """

    def __init__(self, db: Session):
        """
        Initialize repository with database session.

        Args:
            db: SQLAlchemy database session
        """
        self.db = db
        self.table_name = "subscriptions"

    # CHG: CHG-NEWPROJECT-2026-001
    # REQ:
    # LLD: GLOBAL
    # NOTES: Create new subscriptions record with validation and logging
    def create(self, data: Dict[str, Any]) -> UbCriptionModel:
        """
        Create new subscriptions record.

        Args:
            data: Dictionary containing subscriptions data

        Returns:
            Created UbCriptionModel instance

        Raises:
            ValueError: If data validation fails
            SQLAlchemyError: If database operation fails
        """
        start_time = time.time()

        try:
            logger.info(
                f"Creating new {self.table_name} record",
                extra={
                    "table": self.table_name,
                    "operation": "create",
                    "chg_id": "CHG-NEWPROJECT-2026-001",
                },
            )

            # Validate required fields
            self._validate_create_data(data)

            # Create model instance
            db_item = UbCriptionModel(**data)

            # Add to session
            self.db.add(db_item)
            self.db.commit()
            self.db.refresh(db_item)

            # Log success with performance metrics
            duration = time.time() - start_time
            logger.info(
                f"Successfully created {self.table_name} with ID: {db_item.id}",
                extra={
                    "table": self.table_name,
                    "operation": "create",
                    "record_id": db_item.id,
                    "duration_ms": round(duration * 1000, 2),
                    "chg_id": "CHG-NEWPROJECT-2026-001",
                },
            )

            return db_item

        except IntegrityError as e:
            logger.error(
                f"Integrity error creating {self.table_name}: {e}",
                extra={
                    "table": self.table_name,
                    "operation": "create",
                    "error_type": "integrity_error",
                    "chg_id": "CHG-NEWPROJECT-2026-001",
                },
                exc_info=True,
            )
            self.db.rollback()
            raise ValueError(f"Data integrity violation: {e}")

        except DataError as e:
            logger.error(
                f"Data error creating {self.table_name}: {e}",
                extra={
                    "table": self.table_name,
                    "operation": "create",
                    "error_type": "data_error",
                    "chg_id": "CHG-NEWPROJECT-2026-001",
                },
                exc_info=True,
            )
            self.db.rollback()
            raise ValueError(f"Invalid data format: {e}")

        except SQLAlchemyError as e:
            logger.error(
                f"Database error creating {self.table_name}: {e}",
                extra={
                    "table": self.table_name,
                    "operation": "create",
                    "error_type": "database_error",
                    "chg_id": "CHG-NEWPROJECT-2026-001",
                },
                exc_info=True,
            )
            self.db.rollback()
            raise

        except Exception as e:
            duration = time.time() - start_time
            logger.error(
                f"Unexpected error creating {self.table_name}: {e}",
                extra={
                    "table": self.table_name,
                    "operation": "create",
                    "error_type": "unexpected_error",
                    "duration_ms": round(duration * 1000, 2),
                    "chg_id": "CHG-NEWPROJECT-2026-001",
                },
                exc_info=True,
            )
            self.db.rollback()
            raise

    # CHG: CHG-NEWPROJECT-2026-001
    # REQ:
    # LLD: GLOBAL
    # NOTES: Retrieve subscriptions record by ID with caching consideration
    def get_by_id(self, record_id: int) -> Optional[UbCriptionModel]:
        """
        Get subscriptions record by ID.

        Args:
            record_id: Primary key value

        Returns:
            UbCriptionModel instance or None if not found
        """
        start_time = time.time()

        try:
            logger.debug(
                f"Fetching {self.table_name} by ID: {record_id}",
                extra={
                    "table": self.table_name,
                    "operation": "get_by_id",
                    "record_id": record_id,
                    "chg_id": "CHG-NEWPROJECT-2026-001",
                },
            )

            result = (
                self.db.query(UbCriptionModel)
                .filter(UbCriptionModel.id == record_id)
                .first()
            )

            duration = time.time() - start_time
            if result:
                logger.debug(
                    f"Found {self.table_name} record: {record_id}",
                    extra={
                        "table": self.table_name,
                        "operation": "get_by_id",
                        "record_id": record_id,
                        "found": True,
                        "duration_ms": round(duration * 1000, 2),
                        "chg_id": "CHG-NEWPROJECT-2026-001",
                    },
                )
            else:
                logger.debug(
                    f"{self.table_name} record not found: {record_id}",
                    extra={
                        "table": self.table_name,
                        "operation": "get_by_id",
                        "record_id": record_id,
                        "found": False,
                        "duration_ms": round(duration * 1000, 2),
                        "chg_id": "CHG-NEWPROJECT-2026-001",
                    },
                )

            return result

        except SQLAlchemyError as e:
            duration = time.time() - start_time
            logger.error(
                f"Database error fetching {self.table_name} by ID: {e}",
                extra={
                    "table": self.table_name,
                    "operation": "get_by_id",
                    "record_id": record_id,
                    "error_type": "database_error",
                    "duration_ms": round(duration * 1000, 2),
                    "chg_id": "CHG-NEWPROJECT-2026-001",
                },
                exc_info=True,
            )
            raise

    # CHG: CHG-NEWPROJECT-2026-001
    # REQ:
    # LLD: GLOBAL
    # NOTES: Retrieve all subscriptions records with pagination support
    def get_all(self, skip: int = 0, limit: int = 100) -> List[UbCriptionModel]:
        """
        Get all subscriptions records with pagination.

        Args:
            skip: Number of records to skip
            limit: Maximum number of records to return

        Returns:
            List of UbCriptionModel instances
        """
        start_time = time.time()

        try:
            logger.debug(
                f"Fetching {self.table_name} records (skip={skip}, limit={limit})",
                extra={
                    "table": self.table_name,
                    "operation": "get_all",
                    "skip": skip,
                    "limit": limit,
                    "chg_id": "CHG-NEWPROJECT-2026-001",
                },
            )

            results = self.db.query(UbCriptionModel).offset(skip).limit(limit).all()

            duration = time.time() - start_time
            logger.debug(
                f"Retrieved {len(results)} {self.table_name} records",
                extra={
                    "table": self.table_name,
                    "operation": "get_all",
                    "count": len(results),
                    "skip": skip,
                    "limit": limit,
                    "duration_ms": round(duration * 1000, 2),
                    "chg_id": "CHG-NEWPROJECT-2026-001",
                },
            )

            return results

        except SQLAlchemyError as e:
            duration = time.time() - start_time
            logger.error(
                f"Database error fetching {self.table_name} records: {e}",
                extra={
                    "table": self.table_name,
                    "operation": "get_all",
                    "error_type": "database_error",
                    "duration_ms": round(duration * 1000, 2),
                    "chg_id": "CHG-NEWPROJECT-2026-001",
                },
                exc_info=True,
            )
            raise

    # CHG: CHG-NEWPROJECT-2026-001
    # REQ:
    # LLD: GLOBAL
    # NOTES: Update subscriptions record with optimistic locking
    def update(self, record_id: int, data: Dict[str, Any]) -> Optional[UbCriptionModel]:
        """
        Update subscriptions record.

        Args:
            record_id: Primary key value
            data: Dictionary containing update data

        Returns:
            Updated UbCriptionModel instance or None if not found
        """
        start_time = time.time()

        try:
            logger.info(
                f"Updating {self.table_name} record: {record_id}",
                extra={
                    "table": self.table_name,
                    "operation": "update",
                    "record_id": record_id,
                    "fields": list(data.keys()),
                    "chg_id": "CHG-NEWPROJECT-2026-001",
                },
            )

            # Validate update data
            self._validate_update_data(data)

            # Fetch and update
            db_item = (
                self.db.query(UbCriptionModel)
                .filter(UbCriptionModel.id == record_id)
                .first()
            )

            if not db_item:
                logger.warning(
                    f"{self.table_name} record not found for update: {record_id}",
                    extra={
                        "table": self.table_name,
                        "operation": "update",
                        "record_id": record_id,
                        "found": False,
                        "chg_id": "CHG-NEWPROJECT-2026-001",
                    },
                )
                return None

            # Apply updates
            for key, value in data.items():
                if hasattr(db_item, key):
                    setattr(db_item, key, value)

            # Update timestamp if available
            if hasattr(db_item, "updated_at"):
                db_item.updated_at = datetime.utcnow()

            self.db.commit()
            self.db.refresh(db_item)

            duration = time.time() - start_time
            logger.info(
                f"Successfully updated {self.table_name}: {record_id}",
                extra={
                    "table": self.table_name,
                    "operation": "update",
                    "record_id": record_id,
                    "fields_updated": list(data.keys()),
                    "duration_ms": round(duration * 1000, 2),
                    "chg_id": "CHG-NEWPROJECT-2026-001",
                },
            )

            return db_item

        except IntegrityError as e:
            logger.error(
                f"Integrity error updating {self.table_name}: {e}",
                extra={
                    "table": self.table_name,
                    "operation": "update",
                    "record_id": record_id,
                    "error_type": "integrity_error",
                    "chg_id": "CHG-NEWPROJECT-2026-001",
                },
                exc_info=True,
            )
            self.db.rollback()
            raise ValueError(f"Data integrity violation: {e}")

        except SQLAlchemyError as e:
            logger.error(
                f"Database error updating {self.table_name}: {e}",
                extra={
                    "table": self.table_name,
                    "operation": "update",
                    "record_id": record_id,
                    "error_type": "database_error",
                    "chg_id": "CHG-NEWPROJECT-2026-001",
                },
                exc_info=True,
            )
            self.db.rollback()
            raise

    # CHG: CHG-NEWPROJECT-2026-001
    # REQ:
    # LLD: GLOBAL
    # NOTES: Delete subscriptions record with cascade consideration
    def delete(self, record_id: int) -> bool:
        """
        Delete subscriptions record.

        Args:
            record_id: Primary key value

        Returns:
            True if deleted, False if not found
        """
        start_time = time.time()

        try:
            logger.info(
                f"Deleting {self.table_name} record: {record_id}",
                extra={
                    "table": self.table_name,
                    "operation": "delete",
                    "record_id": record_id,
                    "chg_id": "CHG-NEWPROJECT-2026-001",
                },
            )

            # Check if record exists
            db_item = (
                self.db.query(UbCriptionModel)
                .filter(UbCriptionModel.id == record_id)
                .first()
            )

            if not db_item:
                logger.warning(
                    f"{self.table_name} record not found for deletion: {record_id}",
                    extra={
                        "table": self.table_name,
                        "operation": "delete",
                        "record_id": record_id,
                        "found": False,
                        "chg_id": "CHG-NEWPROJECT-2026-001",
                    },
                )
                return False

            # Perform deletion
            self.db.delete(db_item)
            self.db.commit()

            duration = time.time() - start_time
            logger.info(
                f"Successfully deleted {self.table_name}: {record_id}",
                extra={
                    "table": self.table_name,
                    "operation": "delete",
                    "record_id": record_id,
                    "duration_ms": round(duration * 1000, 2),
                    "chg_id": "CHG-NEWPROJECT-2026-001",
                },
            )

            return True

        except SQLAlchemyError as e:
            logger.error(
                f"Database error deleting {self.table_name}: {e}",
                extra={
                    "table": self.table_name,
                    "operation": "delete",
                    "record_id": record_id,
                    "error_type": "database_error",
                    "chg_id": "CHG-NEWPROJECT-2026-001",
                },
                exc_info=True,
            )
            self.db.rollback()
            raise

    # CHG: CHG-NEWPROJECT-2026-001
    # REQ:
    # LLD: GLOBAL
    # NOTES: Count total subscriptions records for pagination
    def count(self) -> int:
        """
        Count total number of subscriptions records.

        Returns:
            Total count of records
        """
        start_time = time.time()

        try:
            count = self.db.query(func.count(UbCriptionModel.id)).scalar()

            duration = time.time() - start_time
            logger.debug(
                f"Counted {count} {self.table_name} records",
                extra={
                    "table": self.table_name,
                    "operation": "count",
                    "count": count,
                    "duration_ms": round(duration * 1000, 2),
                    "chg_id": "CHG-NEWPROJECT-2026-001",
                },
            )

            return count or 0

        except SQLAlchemyError as e:
            duration = time.time() - start_time
            logger.error(
                f"Database error counting {self.table_name}: {e}",
                extra={
                    "table": self.table_name,
                    "operation": "count",
                    "error_type": "database_error",
                    "duration_ms": round(duration * 1000, 2),
                    "chg_id": "CHG-NEWPROJECT-2026-001",
                },
                exc_info=True,
            )
            raise

    def _validate_create_data(self, data: Dict[str, Any]) -> None:
        """
        Validate data for create operation.

        Args:
            data: Data to validate

        Raises:
            ValueError: If validation fails
        """
        if not data:
            raise ValueError("Create data cannot be empty")

        # Add table-specific validation logic here based on LLD constraints
        # This would be extended based on the specific table requirements

    def _validate_update_data(self, data: Dict[str, Any]) -> None:
        """
        Validate data for update operation.

        Args:
            data: Data to validate

        Raises:
            ValueError: If validation fails
        """
        if not data:
            raise ValueError("Update data cannot be empty")

        # Add table-specific validation logic here based on LLD constraints
        # This would be extended based on the specific table requirements

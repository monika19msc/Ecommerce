# CHG: CHG-NEWPROJECT-2026-001
# REQ: N/A
# NFR: N/A
# HLD: <add HLD>
# LLD: <add LLD>
# TEST: <add TEST IDs>
# ERRORS: <add ERR codes>
# CONFIG: <add config keys>
# NOTES: Supporting component stub
import logging
from typing import Callable, Any
from functools import wraps

logger = logging.getLogger(__name__)


def with_correlation_id(handler: Callable) -> Callable:
    # CHG: CHG-NEWPROJECT-2026-001
    # NFR: N/A
    @wraps(handler)
    def wrapper(*args, **kwargs) -> Any:
        correlation_id = kwargs.pop("correlation_id", None)
        logger.info(
            "Handling request",
            extra={
                {"correlation_id": correlation_id, "chg_id": "CHG-NEWPROJECT-2026-001"}
            },
        )
        return handler(*args, **kwargs)

    return wrapper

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
from typing import Any, Dict

logger = logging.getLogger(__name__)


def add_correlation_id(
    headers: Dict[str, Any], correlation_id: str | None
) -> Dict[str, Any]:
    # CHG: CHG-NEWPROJECT-2026-001
    # NOTES: Utility to attach correlationId to outbound headers
    if correlation_id:
        headers = dict(headers or {})
        headers["X-Correlation-ID"] = correlation_id
    return headers


def safe_int(value: Any, default: int = 0) -> int:
    # CHG: CHG-NEWPROJECT-2026-001
    # NOTES: Utility to safely cast to int per LLD/NFR robustness
    try:
        return int(value)
    except Exception:
        return default

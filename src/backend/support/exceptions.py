# CHG: CHG-NEWPROJECT-2026-001
# REQ: N/A
# NFR: N/A
# HLD: <add HLD>
# LLD: <add LLD>
# TEST: <add TEST IDs>
# ERRORS: <add ERR codes>
# CONFIG: <add config keys>
# NOTES: Supporting component stub


class CHGBaseError(Exception):
    """Base CHG exception with ERR code and REQ mapping."""

    def __init__(
        self, err_code: str, message: str, req_ids=None, correlation_id: str = None
    ):
        super().__init__(message)
        self.err_code = err_code
        self.req_ids = req_ids or []
        self.correlation_id = correlation_id


class ValidationError(CHGBaseError):
    def __init__(self, message: str, req_ids=None, correlation_id: str = None):
        super().__init__("ERR-VALIDATION", message, req_ids, correlation_id)


class UnauthorizedError(CHGBaseError):
    def __init__(self, message: str, req_ids=None, correlation_id: str = None):
        super().__init__("ERR-UNAUTHORIZED", message, req_ids, correlation_id)

from typing import Any


class ApplicationError(Exception):
    status_code = 500
    code = "internal_error"

    def __init__(
        self, message: str, errors: list[dict[str, Any]] | None = None
    ) -> None:
        super().__init__(message)
        self.message = message
        self.errors = errors or []


class BadRequestError(ApplicationError):
    status_code = 400
    code = "bad_request"


class UnauthorizedError(ApplicationError):
    status_code = 401
    code = "unauthorized"


class ForbiddenError(ApplicationError):
    status_code = 403
    code = "forbidden"


class NotFoundError(ApplicationError):
    status_code = 404
    code = "not_found"


class ConflictError(ApplicationError):
    status_code = 409
    code = "conflict"

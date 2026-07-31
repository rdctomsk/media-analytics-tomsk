import logging
from typing import Any

from fastapi import FastAPI, HTTPException, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from app.core.exceptions import ApplicationError

logger = logging.getLogger(__name__)


def _error_response(
    status_code: int,
    message: str,
    errors: list[dict[str, Any]],
) -> JSONResponse:
    return JSONResponse(
        status_code=status_code,
        content={
            "success": False,
            "message": message,
            "data": None,
            "errors": errors,
        },
    )


def register_exception_handlers(app: FastAPI) -> None:
    @app.exception_handler(ApplicationError)
    async def application_error_handler(
        _: Request, exc: ApplicationError
    ) -> JSONResponse:
        errors = exc.errors or [{"code": exc.code, "message": exc.message}]
        return _error_response(exc.status_code, exc.message, errors)

    @app.exception_handler(HTTPException)
    async def http_error_handler(_: Request, exc: HTTPException) -> JSONResponse:
        message = str(exc.detail)
        return _error_response(
            exc.status_code,
            message,
            [{"code": f"http_{exc.status_code}", "message": message}],
        )

    @app.exception_handler(RequestValidationError)
    async def validation_error_handler(
        _: Request, exc: RequestValidationError
    ) -> JSONResponse:
        errors = [
            {
                "code": error["type"],
                "message": error["msg"],
                "field": ".".join(str(part) for part in error["loc"]),
            }
            for error in exc.errors()
        ]
        return _error_response(422, "Validation error", errors)

    @app.exception_handler(Exception)
    async def unexpected_error_handler(
        request: Request, exc: Exception
    ) -> JSONResponse:
        logger.exception("Unhandled error on %s", request.url.path, exc_info=exc)
        return _error_response(
            500,
            "Internal server error",
            [{"code": "internal_error", "message": "Internal server error"}],
        )

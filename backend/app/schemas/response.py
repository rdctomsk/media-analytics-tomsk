from typing import Any

from pydantic import BaseModel


class ErrorDetail(BaseModel):
    code: str
    message: str
    field: str | None = None


class ApiResponse[DataT](BaseModel):
    success: bool
    message: str
    data: DataT | None = None
    errors: list[ErrorDetail] = []


class HealthStatus(BaseModel):
    status: str


class ComponentsHealth(BaseModel):
    api: str
    database: str
    redis: str


def success_response(data: Any = None, message: str = "OK") -> dict[str, Any]:
    return {"success": True, "message": message, "data": data, "errors": []}

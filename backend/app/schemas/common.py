from datetime import datetime

from pydantic import BaseModel, ConfigDict, field_validator


class SchemaBase(BaseModel):
    model_config = ConfigDict(from_attributes=True)


class TimezoneAwareMixin(BaseModel):
    @field_validator("*")
    @classmethod
    def validate_aware_datetimes(cls, value: object) -> object:
        if isinstance(value, datetime) and (
            value.tzinfo is None or value.utcoffset() is None
        ):
            raise ValueError("datetime must include a timezone")
        return value

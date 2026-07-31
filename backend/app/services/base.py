from uuid import UUID

from pydantic import BaseModel
from sqlalchemy.exc import IntegrityError

from app.core.exceptions import ConflictError, NotFoundError
from app.db.base import BaseEntity
from app.repositories.base import BaseRepository


class BaseService[ModelT: BaseEntity]:
    resource_name = "Resource"

    def __init__(self, repository: BaseRepository[ModelT]) -> None:
        self.repository = repository

    async def get(self, entity_id: UUID) -> ModelT:
        entity = await self.repository.get(entity_id)
        if entity is None:
            raise NotFoundError(f"{self.resource_name} not found")
        return entity

    async def list(self, offset: int, limit: int) -> list[ModelT]:
        return await self.repository.list(offset, limit)

    async def create(self, data: BaseModel) -> ModelT:
        try:
            return await self.repository.create(data)
        except IntegrityError as exc:
            raise ConflictError(
                f"{self.resource_name} conflicts with existing data"
            ) from exc

    async def update(self, entity_id: UUID, data: BaseModel) -> ModelT:
        entity = await self.get(entity_id)
        try:
            return await self.repository.update(entity, data)
        except IntegrityError as exc:
            raise ConflictError(
                f"{self.resource_name} conflicts with existing data"
            ) from exc

    async def delete(self, entity_id: UUID) -> None:
        entity = await self.get(entity_id)
        await self.repository.delete(entity)

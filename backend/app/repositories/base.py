from typing import Any, cast
from uuid import UUID

from pydantic import BaseModel
from sqlalchemy import exists as sql_exists
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.base import BaseEntity


class BaseRepository[ModelT: BaseEntity]:
    def __init__(self, session: AsyncSession, model: type[ModelT]) -> None:
        self.session = session
        self.model = model

    async def get(self, entity_id: UUID) -> ModelT | None:
        return await self.session.get(self.model, entity_id)

    async def get_by_id(self, entity_id: UUID) -> ModelT | None:
        return await self.get(entity_id)

    async def paginate(self, offset: int = 0, limit: int = 100) -> list[ModelT]:
        order_column = cast(Any, self.model).id
        statement = (
            select(self.model).order_by(order_column).offset(offset).limit(limit)
        )
        result = await self.session.scalars(statement)
        return list(result.all())

    async def list(self, offset: int = 0, limit: int = 100) -> list[ModelT]:
        return await self.paginate(offset, limit)

    async def create(self, data: BaseModel) -> ModelT:
        entity = self.model(**data.model_dump())
        self.session.add(entity)
        await self.session.flush()
        await self.session.refresh(entity)
        return entity

    async def update(self, entity: ModelT, data: BaseModel) -> ModelT:
        values: dict[str, Any] = data.model_dump(exclude_unset=True)
        for field, value in values.items():
            setattr(entity, field, value)
        await self.session.flush()
        await self.session.refresh(entity)
        return entity

    async def delete(self, entity: ModelT) -> None:
        await self.session.delete(entity)
        await self.session.flush()

    async def exists(self, entity_id: UUID) -> bool:
        statement = select(sql_exists().where(self.model.id == entity_id))
        return bool(await self.session.scalar(statement))

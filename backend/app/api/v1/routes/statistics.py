from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Query, status

from app.db.session import SessionDep
from app.schemas import (
    StatisticsDailyCreate,
    StatisticsDailyResponse,
    StatisticsDailyUpdate,
)
from app.schemas.response import ApiResponse, success_response
from app.services import StatisticsService

router = APIRouter(prefix="/statistics", tags=["statistics"])


@router.get(
    "",
    summary="List statistics",
    description="Returns a paginated statistics collection.",
    response_model=ApiResponse[list[StatisticsDailyResponse]],
    status_code=status.HTTP_200_OK,
)
async def list_statistics(
    session: SessionDep,
    offset: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=1, le=500)] = 100,
) -> dict[str, object]:
    return success_response(await StatisticsService(session).list(offset, limit))


@router.get(
    "/{statistics_id}",
    summary="Get statistics",
    description="Returns statistics by UUID.",
    response_model=ApiResponse[StatisticsDailyResponse],
    status_code=status.HTTP_200_OK,
)
async def get_statistics(
    statistics_id: UUID,
    session: SessionDep,
) -> dict[str, object]:
    return success_response(await StatisticsService(session).get(statistics_id))


@router.post(
    "",
    summary="Create statistics",
    description="Creates a statistics record.",
    response_model=ApiResponse[StatisticsDailyResponse],
    status_code=status.HTTP_201_CREATED,
)
async def create_statistics(
    data: StatisticsDailyCreate,
    session: SessionDep,
) -> dict[str, object]:
    return success_response(await StatisticsService(session).create(data), "Created")


@router.put(
    "/{statistics_id}",
    summary="Update statistics",
    description="Updates statistics by UUID.",
    response_model=ApiResponse[StatisticsDailyResponse],
    status_code=status.HTTP_200_OK,
)
async def update_statistics(
    statistics_id: UUID,
    data: StatisticsDailyUpdate,
    session: SessionDep,
) -> dict[str, object]:
    return success_response(
        await StatisticsService(session).update(statistics_id, data)
    )


@router.delete(
    "/{statistics_id}",
    summary="Delete statistics",
    description="Deletes statistics by UUID.",
    response_model=ApiResponse[None],
    status_code=status.HTTP_200_OK,
)
async def delete_statistics(
    statistics_id: UUID,
    session: SessionDep,
) -> dict[str, object]:
    await StatisticsService(session).delete(statistics_id)
    return success_response(message="Deleted")

from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Query, status

from app.db.session import SessionDep
from app.schemas import PlatformCreate, PlatformResponse, PlatformUpdate
from app.schemas.response import ApiResponse, success_response
from app.services import PlatformService

router = APIRouter(prefix="/platforms", tags=["platforms"])


@router.get(
    "",
    summary="List platforms",
    description="Returns a paginated platform collection.",
    response_model=ApiResponse[list[PlatformResponse]],
    status_code=status.HTTP_200_OK,
)
async def list_platforms(
    session: SessionDep,
    offset: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=1, le=500)] = 100,
) -> dict[str, object]:
    data = await PlatformService(session).list(offset, limit)
    return success_response(data)


@router.get(
    "/{platform_id}",
    summary="Get platform",
    description="Returns a platform by UUID.",
    response_model=ApiResponse[PlatformResponse],
    status_code=status.HTTP_200_OK,
)
async def get_platform(
    platform_id: UUID,
    session: SessionDep,
) -> dict[str, object]:
    return success_response(await PlatformService(session).get(platform_id))


@router.post(
    "",
    summary="Create platform",
    description="Creates a platform.",
    response_model=ApiResponse[PlatformResponse],
    status_code=status.HTTP_201_CREATED,
)
async def create_platform(
    data: PlatformCreate,
    session: SessionDep,
) -> dict[str, object]:
    return success_response(await PlatformService(session).create(data), "Created")


@router.put(
    "/{platform_id}",
    summary="Update platform",
    description="Updates a platform by UUID.",
    response_model=ApiResponse[PlatformResponse],
    status_code=status.HTTP_200_OK,
)
async def update_platform(
    platform_id: UUID,
    data: PlatformUpdate,
    session: SessionDep,
) -> dict[str, object]:
    return success_response(await PlatformService(session).update(platform_id, data))


@router.delete(
    "/{platform_id}",
    summary="Delete platform",
    description="Deletes a platform by UUID.",
    response_model=ApiResponse[None],
    status_code=status.HTTP_200_OK,
)
async def delete_platform(platform_id: UUID, session: SessionDep) -> dict[str, object]:
    await PlatformService(session).delete(platform_id)
    return success_response(message="Deleted")

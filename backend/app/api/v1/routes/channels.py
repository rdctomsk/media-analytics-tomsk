from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Query, status

from app.db.session import SessionDep
from app.schemas import ChannelCreate, ChannelResponse, ChannelUpdate
from app.schemas.response import ApiResponse, success_response
from app.services import ChannelService

router = APIRouter(prefix="/channels", tags=["channels"])


@router.get(
    "",
    summary="List channels",
    description="Returns a paginated channel collection.",
    response_model=ApiResponse[list[ChannelResponse]],
    status_code=status.HTTP_200_OK,
)
async def list_channels(
    session: SessionDep,
    offset: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=1, le=500)] = 100,
) -> dict[str, object]:
    return success_response(await ChannelService(session).list(offset, limit))


@router.get(
    "/{channel_id}",
    summary="Get channel",
    description="Returns a channel by UUID.",
    response_model=ApiResponse[ChannelResponse],
    status_code=status.HTTP_200_OK,
)
async def get_channel(channel_id: UUID, session: SessionDep) -> dict[str, object]:
    return success_response(await ChannelService(session).get(channel_id))


@router.post(
    "",
    summary="Create channel",
    description="Creates a channel.",
    response_model=ApiResponse[ChannelResponse],
    status_code=status.HTTP_201_CREATED,
)
async def create_channel(
    data: ChannelCreate,
    session: SessionDep,
) -> dict[str, object]:
    return success_response(await ChannelService(session).create(data), "Created")


@router.put(
    "/{channel_id}",
    summary="Update channel",
    description="Updates a channel by UUID.",
    response_model=ApiResponse[ChannelResponse],
    status_code=status.HTTP_200_OK,
)
async def update_channel(
    channel_id: UUID,
    data: ChannelUpdate,
    session: SessionDep,
) -> dict[str, object]:
    return success_response(await ChannelService(session).update(channel_id, data))


@router.delete(
    "/{channel_id}",
    summary="Delete channel",
    description="Deletes a channel by UUID.",
    response_model=ApiResponse[None],
    status_code=status.HTTP_200_OK,
)
async def delete_channel(channel_id: UUID, session: SessionDep) -> dict[str, object]:
    await ChannelService(session).delete(channel_id)
    return success_response(message="Deleted")

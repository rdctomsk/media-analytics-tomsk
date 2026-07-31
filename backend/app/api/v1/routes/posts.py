from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Query, status

from app.db.session import SessionDep
from app.schemas import PostCreate, PostResponse, PostUpdate
from app.schemas.response import ApiResponse, success_response
from app.services import PostService

router = APIRouter(prefix="/posts", tags=["posts"])


@router.get(
    "",
    summary="List posts",
    description="Returns a paginated post collection.",
    response_model=ApiResponse[list[PostResponse]],
    status_code=status.HTTP_200_OK,
)
async def list_posts(
    session: SessionDep,
    offset: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=1, le=500)] = 100,
) -> dict[str, object]:
    return success_response(await PostService(session).list(offset, limit))


@router.get(
    "/{post_id}",
    summary="Get post",
    description="Returns a post by UUID.",
    response_model=ApiResponse[PostResponse],
    status_code=status.HTTP_200_OK,
)
async def get_post(post_id: UUID, session: SessionDep) -> dict[str, object]:
    return success_response(await PostService(session).get(post_id))


@router.post(
    "",
    summary="Create post",
    description="Creates a post.",
    response_model=ApiResponse[PostResponse],
    status_code=status.HTTP_201_CREATED,
)
async def create_post(data: PostCreate, session: SessionDep) -> dict[str, object]:
    return success_response(await PostService(session).create(data), "Created")


@router.put(
    "/{post_id}",
    summary="Update post",
    description="Updates a post by UUID.",
    response_model=ApiResponse[PostResponse],
    status_code=status.HTTP_200_OK,
)
async def update_post(
    post_id: UUID,
    data: PostUpdate,
    session: SessionDep,
) -> dict[str, object]:
    return success_response(await PostService(session).update(post_id, data))


@router.delete(
    "/{post_id}",
    summary="Delete post",
    description="Deletes a post by UUID.",
    response_model=ApiResponse[None],
    status_code=status.HTTP_200_OK,
)
async def delete_post(post_id: UUID, session: SessionDep) -> dict[str, object]:
    await PostService(session).delete(post_id)
    return success_response(message="Deleted")

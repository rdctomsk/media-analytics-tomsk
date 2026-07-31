from sqlalchemy.ext.asyncio import AsyncSession

from app.models import Post
from app.repositories import PostRepository
from app.services.base import BaseService


class PostService(BaseService[Post]):
    resource_name = "Post"

    def __init__(self, session: AsyncSession) -> None:
        super().__init__(PostRepository(session))

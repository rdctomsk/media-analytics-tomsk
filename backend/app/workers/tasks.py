import logging

from app.workers.celery_app import celery_app

logger = logging.getLogger(__name__)


@celery_app.task(name="app.workers.tasks.ping")  # type: ignore[misc]
def ping() -> str:
    message = "Celery ping task completed"
    logger.info(message)
    return message

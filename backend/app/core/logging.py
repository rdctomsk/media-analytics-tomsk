import logging
import sys

SUPPORTED_LEVELS = {"DEBUG", "INFO", "WARNING", "ERROR"}


def configure_logging(level: str = "INFO") -> None:
    normalized_level = level.upper()
    if normalized_level not in SUPPORTED_LEVELS:
        normalized_level = "INFO"
    logging.basicConfig(
        level=getattr(logging, normalized_level),
        format=(
            "%(asctime)s %(levelname)s %(name)s request_id=%(request_id)s %(message)s"
        ),
        handlers=[logging.StreamHandler(sys.stdout)],
        force=True,
    )
    request_id_filter = RequestIdFilter()
    root_logger = logging.getLogger()
    for handler in root_logger.handlers:
        handler.addFilter(request_id_filter)


class RequestIdFilter(logging.Filter):
    def filter(self, record: logging.LogRecord) -> bool:
        if not hasattr(record, "request_id"):
            record.request_id = "-"
        return True

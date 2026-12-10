import logging
from logging.handlers import RotatingFileHandler

def setup_logging():
    handler = RotatingFileHandler(
        "guardian.log",
        maxBytes=1_000_000,
        backupCount=3,
        encoding="utf-8"
    )

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s",
        handlers=[handler, logging.StreamHandler()]
    )

    return logging.getLogger("Guardian")

logger = setup_logging()

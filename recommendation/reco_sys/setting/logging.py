import logging
import os

logging_file_dir = os.getenv("LOG_DIR", "/app/logs")


def _ensure_file_handler(logger_name, file_name):
    logger = logging.getLogger(logger_name)
    target_path = os.path.join(logging_file_dir, file_name)

    if not any(isinstance(handler, logging.FileHandler) and handler.baseFilename == target_path for handler in logger.handlers):
        handler = logging.FileHandler(target_path)
        handler.setFormatter(logging.Formatter("%(message)s"))
        logger.addHandler(handler)

    logger.setLevel(logging.INFO)


def create_logger():
    os.makedirs(logging_file_dir, exist_ok=True)
    _ensure_file_handler("offline", "offline.log")
    _ensure_file_handler("online", "online.log")
    _ensure_file_handler("recommend", "recommend.log")

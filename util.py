import logging
import sys

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger("anime-recommender")


class CustomException(Exception):
    def __init__(self, message, error=None):
        _, _, tb = sys.exc_info()
        location = f"{tb.tb_frame.f_code.co_filename}:{tb.tb_lineno}" if tb else "Unknown"
        super().__init__(f"{message} | {error} | {location}")

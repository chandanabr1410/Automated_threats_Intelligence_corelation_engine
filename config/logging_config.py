"""
config/logging_config.py

Basic logging setup used across modules.
You can extend this to use file handlers, rotating handlers, or structured logging.
"""

import logging

LOG_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
DEFAULT_LEVEL = logging.DEBUG

logging.basicConfig(level=DEFAULT_LEVEL, format=LOG_FORMAT)
logger = logging.getLogger("atice")

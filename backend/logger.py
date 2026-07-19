import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path

from config import LOG_DIR, LOG_FILE, LOG_LEVEL

# ==========================================================
# CREATE LOG DIRECTORY
# ==========================================================

Path(LOG_DIR).mkdir(parents=True, exist_ok=True)

# ==========================================================
# LOGGER CONFIGURATION
# ==========================================================

logger = logging.getLogger("CyberThreatDetection")

logger.setLevel(getattr(logging, LOG_LEVEL.upper()))

# Prevent duplicate logs
logger.propagate = False

# Avoid duplicate handlers
if not logger.handlers:

    # ----------------------------
    # File Handler
    # ----------------------------

    file_handler = RotatingFileHandler(
        LOG_FILE,
        maxBytes=5 * 1024 * 1024,
        backupCount=5,
        encoding="utf-8"
    )

    file_handler.setLevel(logging.INFO)

    # ----------------------------
    # Console Handler
    # ----------------------------

    console_handler = logging.StreamHandler()

    console_handler.setLevel(logging.INFO)

    # ----------------------------
    # Log Format
    # ----------------------------

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
    )

    file_handler.setFormatter(formatter)
    console_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)


# ==========================================================
# HELPER FUNCTIONS
# ==========================================================

def log_info(message: str):
    logger.info(message)


def log_warning(message: str):
    logger.warning(message)


def log_error(message: str):
    logger.error(message)


def log_debug(message: str):
    logger.debug(message)


def log_critical(message: str):
    logger.critical(message)
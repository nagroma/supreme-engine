import os
import logging
from ..config import LOG_DIR

os.makedirs(LOG_DIR, exist_ok=True)

LOG_PATH = os.path.join(LOG_DIR, "document_intake.log")

logging.basicConfig(
    filename=LOG_PATH,
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)

def log_info(msg: str):
    logging.info(msg)

def log_error(msg: str):
    logging.error(msg)

import logging
import os

def get_logger():
    log_dir = "logs"

    # Create logs folder if not exists
    if not os.path.exists(log_dir):
        os.makedirs(log_dir)

    logger = logging.getLogger("API Logger")
    logger.setLevel(logging.INFO)

    # Avoid duplicate handlers
    if not logger.handlers:
        file_handler = logging.FileHandler(os.path.join(log_dir,"test.log"))
        formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)
    return logger
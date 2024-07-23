import sys
import logging


def get_logger(name):
    logger = logging.getLogger(name)
    logger.setLevel("DEBUG")
    custom_handler = logging.StreamHandler(stream=sys.stdout)
    logger.addHandler(custom_handler)
    formatter = logging.Formatter(
        fmt="%(levelname)s | %(name)s | %(asctime)s | %(lineno)s | %(message)s"
    )
    custom_handler.setFormatter(formatter)
    return logger

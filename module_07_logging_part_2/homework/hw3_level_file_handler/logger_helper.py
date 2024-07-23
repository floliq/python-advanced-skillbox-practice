import logging
import sys


class LevelFileHandler(logging.Handler):
    def __init__(self, file_name, mode="a"):
        super().__init__()
        self.file_name = file_name
        self.mode = mode

    def emit(self, record: logging.LogRecord):
        message = self.format(record)
        with open(f"calc_{record.levelname.lower()}.log", mode=self.mode) as file:
            file.write(f"{message}\n")


def get_logger(name):
    logger = logging.getLogger(name)
    logger.setLevel("DEBUG")
    custom_handler = logging.StreamHandler()
    logger.addHandler(custom_handler)
    formatter = logging.Formatter(
        fmt="%(levelname)s | %(name)s | %(asctime)s | %(lineno)s | %(message)s"
    )
    custom_handler = LevelFileHandler("calc_logs.log")
    custom_handler.setFormatter(formatter)
    logger.addHandler(custom_handler)
    return logger

import logging
import logging.config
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


class ACIIFilter(logging.Filter):

    def filter(self, record: logging.LogRecord):
        if record.msg.isascii():
            return True
        return False


def get_logger(name):
    logging.config.dictConfig(dict_config)
    logger = logging.getLogger(name)
    return logger


dict_config = {
    "version": 1,
    "disable_existing_loggers": False,
    "formatters": {
        "base": {
            "format": "%(levelname)s | %(name)s | %(asctime)s | %(lineno)s | %(message)s"
        }
    },
    "filters": {"ascii": {"()": ACIIFilter}},
    "handlers": {
        "console": {
            "class": "logging.StreamHandler",
            "level": "DEBUG",
            "formatter": "base",
            "filters": [
                "ascii",
            ],
        },
        "levelfile": {
            "()": LevelFileHandler,
            "level": "DEBUG",
            "formatter": "base",
            "file_name": "calc_info.log",
            "filters": [
                "ascii",
            ],
        },
        "utils": {
            "class": "logging.handlers.TimedRotatingFileHandler",
            "when": "h",
            "interval": 10,
            "backupCount": 2,
            "level": "INFO",
            "formatter": "base",
            "filename": "utils.log",
            "filters": [
                "ascii",
            ],
        },
        "http": {
            "class": "logging.handlers.HTTPHandler",
            "level": "INFO",
            "formatter": "base",
            "host": "127.0.0.1:5000",
            "url": "/log",
            "method": "POST",
            "filters": [
                "ascii",
            ],
        },
    },
    "loggers": {
        "app": {
            "level": "DEBUG",
            "handlers": ["console", "levelfile", "http"],
        },
        "utils": {
            "level": "DEBUG",
            "handlers": ["console", "utils", "http"],
        },
    },
}

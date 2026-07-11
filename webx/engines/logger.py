import logging
from pathlib import Path


class WebXLogger:
    """
    Central logger used across the entire project.
    """

    def __init__(self, log_file="webx.log", level=logging.INFO):

        log_dir = Path("logs")
        log_dir.mkdir(exist_ok=True)

        self.logger = logging.getLogger("WEBX")
        self.logger.setLevel(level)

        # Prevent duplicate handlers
        if self.logger.handlers:
            return

        formatter = logging.Formatter(
            "[%(asctime)s] [%(levelname)s] %(message)s",
            datefmt="%H:%M:%S"
        )

        # Console output
        console = logging.StreamHandler()
        console.setFormatter(formatter)

        # File output
        file = logging.FileHandler(log_dir / log_file)
        file.setFormatter(formatter)

        self.logger.addHandler(console)
        self.logger.addHandler(file)

    def info(self, message):
        self.logger.info(message)

    def warning(self, message):
        self.logger.warning(message)

    def error(self, message):
        self.logger.error(message)

    def success(self, message):
        self.logger.info(f"SUCCESS | {message}")
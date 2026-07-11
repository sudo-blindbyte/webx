from webx.config.settings import Settings
from webx.engines.logger import WebXLogger
from webx.engines.http_engine import HTTPEngine


class WebX:

    def __init__(self):

        self.settings = Settings()

        self.logger = WebXLogger()

        self.http = HTTPEngine()

        from webx.memory.memory import Memory

        self.memory = Memory()

    def start(self):

        self.logger.success("WEBX initialized successfully.")
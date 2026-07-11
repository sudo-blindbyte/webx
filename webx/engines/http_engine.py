import time
import httpx

from webx.config.settings import Settings
from webx.engines.logger import WebXLogger
from webx.engines.response import WebResponse


class HTTPEngine:

    def __init__(self):

        self.settings = Settings()
        self.logger = WebXLogger()

        self.client = httpx.Client(

            timeout=self.settings.get("scanner", "timeout"),

            follow_redirects=self.settings.get(
                "scanner",
                "follow_redirects"
            ),

            verify=self.settings.get(
                "scanner",
                "verify_ssl"
            ),

            headers={
                "User-Agent":
                self.settings.get(
                    "network",
                    "user_agent"
                )
            }

        )

    def get(self, url):

        self.logger.info(f"GET {url}")

        start = time.perf_counter()

        try:

            response = self.client.get(url)

            elapsed = time.perf_counter() - start

            return WebResponse(response, elapsed)

        except Exception as e:

            self.logger.error(str(e))

            return None

    def post(self, url, data=None):

        self.logger.info(f"POST {url}")

        start = time.perf_counter()

        try:

            response = self.client.post(url, data=data)

            elapsed = time.perf_counter() - start

            return WebResponse(response, elapsed)

        except Exception as e:

            self.logger.error(str(e))

            return None
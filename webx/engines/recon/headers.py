from webx.engines.recon.base import ReconModule
from webx.models.recon_result import ReconResult


class HeadersModule(ReconModule):

    def run(self, app, response):

        return ReconResult(

            module="Headers",

            findings=response.headers,

            confidence=100
        )
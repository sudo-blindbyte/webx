from webx.engines.recon.base import ReconModule
from webx.models.recon_result import ReconResult


class LinksModule(ReconModule):

    def run(self, app, response):

        urls = []

        for link in response.links:

            href = link.get("href")

            if href:

                urls.append(href)

        return ReconResult(

            module="Links",

            findings={

                "urls": urls

            }
        )
from webx.engines.recon.headers import HeadersModule
from webx.engines.recon.links import LinksModule
from webx.engines.recon.forms import FormsModule


class ReconEngine:

    def __init__(self):

        self.modules = [

            HeadersModule(),

            LinksModule(),

            FormsModule()

        ]

    def run(self, app, response):

        results = []

        for module in self.modules:

            results.append(

                module.run(app, response)

            )

        return results
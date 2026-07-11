from webx.engines.recon.base import ReconModule
from webx.models.recon_result import ReconResult


class FormsModule(ReconModule):

    def run(self, app, response):

        forms = []

        for form in response.forms:

            forms.append({

                "action": form.get("action"),

                "method": form.get("method", "GET")

            })

        return ReconResult(

            module="Forms",

            findings={

                "forms": forms

            }
        )
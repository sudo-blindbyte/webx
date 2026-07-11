from webx.models.evidence import Evidence
from webx.models.technology_result import TechnologyResult


class LaravelDetector:

    def detect(self, response):

        score = 0

        evidence = []

        cookies = response.cookies

        if "laravel_session" in cookies:

            evidence.append(

                Evidence(

                    name="Laravel Session Cookie",

                    weight=40

                )

            )

            score += 40

        if "XSRF-TOKEN" in cookies:

            evidence.append(

                Evidence(

                    name="XSRF Token Cookie",

                    weight=20

                )

            )

            score += 20

        confidence = min(score, 100)

        return TechnologyResult(

            name="Laravel",

            confidence=confidence,

            evidence=evidence

        )
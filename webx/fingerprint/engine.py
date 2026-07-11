from webx.engines.fingerprint.technologies.laravel import LaravelDetector


class FingerprintEngine:

    def __init__(self):

        self.detectors = [

            LaravelDetector()

        ]

    def detect(self, response):

        technologies = []

        for detector in self.detectors:

            result = detector.detect(response)

            if result.confidence > 0:

                technologies.append(result)

        technologies.sort(

            key=lambda x: x.confidence,

            reverse=True

        )

        return technologies
from abc import ABC, abstractmethod

from webx.models.recon_result import ReconResult


class ReconModule(ABC):

    @abstractmethod
    def run(self, app, response) -> ReconResult:
        pass
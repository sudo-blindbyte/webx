from dataclasses import dataclass, field


@dataclass
class ReconResult:

    module: str

    findings: dict = field(default_factory=dict)

    confidence: int = 100
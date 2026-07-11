from dataclasses import dataclass, field

from webx.models.evidence import Evidence


@dataclass
class TechnologyResult:

    name: str

    confidence: float

    evidence: list[Evidence] = field(default_factory=list)
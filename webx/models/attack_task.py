from dataclasses import dataclass


@dataclass
class AttackTask:

    module: str

    priority: int

    reason: str
from dataclasses import dataclass


@dataclass
class Evidence:
    """
    One piece of evidence used to identify a technology.
    """

    name: str

    weight: int

    description: str = ""
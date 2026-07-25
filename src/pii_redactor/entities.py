from dataclasses import dataclass


@dataclass
class Entity:
    """
    Represents a detected PII entity.
    """

    entity_type: str
    start: int
    end: int
    score: float = 1.0
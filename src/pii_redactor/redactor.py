from .entities import Entity
from .replacer import PiiReplacer


class PiiRedactor:
    """
    Redacts detected PII entities by replacing them
    with realistic fake values.
    """

    def __init__(self):
        self.replacer = PiiReplacer()

    def redact(
        self,
        text: str,
        entities: list[Entity],
    ) -> str:
        """
        Replace detected entities with fake values.
        """

        # Replace from right to left
        entities = sorted(
            entities,
            key=lambda entity: entity.start,
            reverse=True,
        )

        for entity in entities:

            original = text[
                entity.start:entity.end
            ]

            replacement = self.replacer.get_replacement(
                entity.entity_type,
                original,
            )

            text = (
                text[:entity.start]
                + replacement
                + text[entity.end:]
            )

        return text
from faker import Faker
import random


class PiiReplacer:
    """
    Generates realistic fake values for detected PII.
    The same original value is always replaced with the same fake value.
    """

    def __init__(self):
        self.fake = Faker()
        self.mapping = {}

    def _fake_phone(self) -> str:
        """Generate a fake Indian mobile number."""
        return f"+91 {random.randint(6000000000, 9999999999)}"

    def _fake_ssn(self) -> str:
        """Generate a fake SSN."""
        return (
            f"{random.randint(100,999)}-"
            f"{random.randint(10,99)}-"
            f"{random.randint(1000,9999)}"
        )

    def get_replacement(self, entity_type: str, original: str) -> str:
        """
        Return a consistent fake replacement for a detected entity.
        """

        # Reuse an existing replacement if we've seen this value before.
        if original in self.mapping:
            return self.mapping[original]

        if entity_type == "PERSON":
            replacement = self.fake.name()

        elif entity_type == "EMAIL_ADDRESS":
            replacement = self.fake.email()

        elif entity_type == "PHONE_NUMBER":
            replacement = self._fake_phone()

        elif entity_type == "ORGANIZATION":
            replacement = self.fake.company()

        elif entity_type == "LOCATION":
            replacement = self.fake.address().replace("\n", ", ")

        elif entity_type == "DATE_TIME":
            replacement = str(self.fake.date())

        elif entity_type == "IP_ADDRESS":
            replacement = self.fake.ipv4()

        elif entity_type == "URL":
            replacement = self.fake.url()

        elif entity_type == "SSN":
            replacement = self._fake_ssn()

        elif entity_type == "CREDIT_CARD":
            replacement = self.fake.credit_card_number()

        else:
            replacement = "[REDACTED]"

        self.mapping[original] = replacement
        return replacement
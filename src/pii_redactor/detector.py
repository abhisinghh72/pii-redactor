import re
import spacy

from presidio_analyzer import AnalyzerEngine
from presidio_analyzer.nlp_engine import NlpEngineProvider

from .entities import Entity


class PiiDetector:

    def __init__(self):

        # Configure Presidio to use the small spaCy model
        configuration = {
            "nlp_engine_name": "spacy",
            "models": [
                {
                    "lang_code": "en",
                    "model_name": "en_core_web_sm",
                }
            ],
        }

        provider = NlpEngineProvider(
            nlp_configuration=configuration
        )

        nlp_engine = provider.create_engine()

        self.analyzer = AnalyzerEngine(
            nlp_engine=nlp_engine,
            supported_languages=["en"],
        )

        # Separate spaCy pipeline for custom NER
        self.nlp = spacy.load("en_core_web_sm")

        # We'll let spaCy detect these instead of Presidio.
        self.ignore_presidio = {
            "PERSON",
            "LOCATION",
            "ORGANIZATION",
            "GPE",
            "LOC",
        }

        # Common street suffixes
        self.address_pattern = re.compile(
            r"\b\d{1,5}\s+[A-Za-z0-9.,\-\s]+"
            r"(Street|St|Road|Rd|Lane|Ln|Avenue|Ave|"
            r"Boulevard|Blvd|Drive|Dr|Court|Ct|Circle|Cir|"
            r"Highway|Hwy|Parkway|Pkwy)\b",
            re.IGNORECASE,
        )

    def _detect_presidio(self, text):

        entities = []

        results = self.analyzer.analyze(
            text=text,
            language="en",
            score_threshold=0.70,
        )

        for result in results:

            if result.entity_type in self.ignore_presidio:
                continue

            entities.append(
                Entity(
                    entity_type=result.entity_type,
                    start=result.start,
                    end=result.end,
                    score=result.score,
                )
            )

        return entities

    def _detect_spacy(self, text):

        doc = self.nlp(text)

        mapping = {
            "PERSON": "PERSON",
            "ORG": "ORGANIZATION",
            "GPE": "LOCATION",
            "LOC": "LOCATION",
        }

        entities = []

        for ent in doc.ents:

            if ent.label_ not in mapping:
                continue

            entities.append(
                Entity(
                    entity_type=mapping[ent.label_],
                    start=ent.start_char,
                    end=ent.end_char,
                    score=0.99,
                )
            )

        return entities

    def _detect_addresses(self, text):

        entities = []

        for match in self.address_pattern.finditer(text):

            entities.append(
                Entity(
                    entity_type="ADDRESS",
                    start=match.start(),
                    end=match.end(),
                    score=0.95,
                )
            )

        return entities

    def _remove_duplicates(self, entities):

        unique = {}

        for entity in entities:

            key = (
                entity.start,
                entity.end,
                entity.entity_type,
            )

            if (
                key not in unique
                or entity.score > unique[key].score
            ):
                unique[key] = entity

        return list(unique.values())

    def _remove_overlaps(self, entities):

        entities.sort(
            key=lambda e: (
                -e.score,
                -(e.end - e.start),
            )
        )

        selected = []

        for entity in entities:

            overlap = False

            for chosen in selected:

                if (
                    entity.start < chosen.end
                    and entity.end > chosen.start
                ):
                    overlap = True
                    break

            if not overlap:
                selected.append(entity)

        selected.sort(key=lambda e: e.start)

        return selected

    def detect(self, text):

        entities = []

        entities.extend(
            self._detect_presidio(text)
        )

        entities.extend(
            self._detect_spacy(text)
        )

        entities.extend(
            self._detect_addresses(text)
        )

        entities = self._remove_duplicates(
            entities
        )

        entities = self._remove_overlaps(
            entities
        )

        return entities
import json
from pathlib import Path

from src.pii_redactor.detector import PiiDetector
from src.pii_redactor.utils import read_docx


class AnnotationTool:

    def __init__(self):
        self.detector = PiiDetector()

    def annotate(self, document_path, output_path):

        print("Reading document...")

        text = read_docx(document_path)

        print("Running detector...")

        predictions = self.detector.detect(text)

        predictions = sorted(
            predictions,
            key=lambda x: x.start
        )

        annotations = []

        for entity in predictions:

            annotations.append(
                {
                    "entity_type": entity.entity_type,
                    "start": entity.start,
                    "end": entity.end,
                    "text": text[entity.start:entity.end],
                    "verified": False
                }
            )

        Path(output_path).write_text(
            json.dumps(annotations, indent=4),
            encoding="utf-8"
        )

        print(f"\nGenerated {len(annotations)} annotations.")
        print(f"Saved to {output_path}")


if __name__ == "__main__":

    tool = AnnotationTool()

    tool.annotate(
        "evaluation/sample.docx",
        "evaluation/ground_truth.json"
    )
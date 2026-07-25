import json

from src.pii_redactor.detector import PiiDetector
from src.pii_redactor.metrics import Metrics
from src.pii_redactor.report import print_report, save_report
from src.pii_redactor.utils import read_docx


class Evaluator:
    """
    Evaluates the PII detector against the
    manually annotated ground truth.
    """

    def __init__(self):
        self.detector = PiiDetector()

    @staticmethod
    def load_ground_truth(path: str):
        """
        Load ground truth annotations from JSON.
        """
        with open(path, "r", encoding="utf-8") as file:
            return json.load(file)

    def evaluate(self, document_path: str, ground_truth_path: str):
        """
        Evaluate detector predictions against ground truth.
        """

        # Read document
        text = read_docx(document_path)

        # Run detector
        predictions = self.detector.detect(text)

        # Load ground truth
        ground_truth = self.load_ground_truth(ground_truth_path)

        # Convert predictions into comparable tuples
        predicted_entities = {
            (
                entity.entity_type,
                entity.start,
                entity.end,
                text[entity.start:entity.end],
            )
            for entity in predictions
        }

        # Convert ground truth into comparable tuples
        true_entities = {
            (
                entity["entity_type"],
                entity["start"],
                entity["end"],
                entity["text"],
            )
            for entity in ground_truth
        }

        # Compute evaluation metrics
        tp = len(predicted_entities & true_entities)
        fp = len(predicted_entities - true_entities)
        fn = len(true_entities - predicted_entities)

        # Debug information
        false_positives = predicted_entities - true_entities
        false_negatives = true_entities - predicted_entities

        print("\n" + "=" * 70)
        print("FALSE POSITIVES")
        print("=" * 70)

        if false_positives:
            for entity in sorted(false_positives):
                print(f"Type : {entity[0]}")
                print(f"Text : {entity[3]}")
                print("-" * 50)
        else:
            print("None")

        print("\n" + "=" * 70)
        print("FALSE NEGATIVES")
        print("=" * 70)

        if false_negatives:
            for entity in sorted(false_negatives):
                print(f"Type : {entity[0]}")
                print(f"Text : {entity[3]}")
                print("-" * 50)
        else:
            print("None")

        return Metrics(tp, fp, fn)


def main():

    DOCUMENT = "evaluation/sample.docx"

    GROUND_TRUTH = "evaluation/ground_truth.json"

    OUTPUT = "evaluation/results.json"

    evaluator = Evaluator()

    metrics = evaluator.evaluate(
        DOCUMENT,
        GROUND_TRUTH,
    )

    print_report(metrics)

    save_report(
        metrics,
        OUTPUT,
    )


if __name__ == "__main__":
    main()
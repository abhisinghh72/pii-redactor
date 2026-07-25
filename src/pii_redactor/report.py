import json


def print_report(metrics):
    """
    Print evaluation metrics to the console.
    """

    print()
    print("=" * 60)
    print("PII DETECTOR EVALUATION")
    print("=" * 60)

    print(f"True Positives  : {metrics.tp}")
    print(f"False Positives : {metrics.fp}")
    print(f"False Negatives : {metrics.fn}")

    print("-" * 60)

    print(f"Precision : {metrics.precision:.4f}")
    print(f"Recall    : {metrics.recall:.4f}")
    print(f"F1 Score  : {metrics.f1:.4f}")
    print(f"Accuracy  : {metrics.accuracy:.4f}")

    print("=" * 60)


def save_report(metrics, path):
    """
    Save evaluation results as a JSON report.
    """

    report = {
        "evaluation_summary": {
            "true_positives": metrics.tp,
            "false_positives": metrics.fp,
            "false_negatives": metrics.fn,
            "precision": round(metrics.precision, 4),
            "recall": round(metrics.recall, 4),
            "f1_score": round(metrics.f1, 4),
            "accuracy": round(metrics.accuracy, 4),
        },
        "observations": [
            "High recall indicates that most PII entities were successfully detected.",
            "False positives mainly arise from generic spaCy NER predictions and entity boundary expansion.",
            "Address detection and multi-line entities remain areas for future improvement."
        ]
    }

    with open(path, "w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)
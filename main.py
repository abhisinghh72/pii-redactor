import argparse

from src.pii_redactor.detector import PiiDetector
from src.pii_redactor.document_utils import (
    load_document,
    get_text_blocks,
    save_document,
)
from src.pii_redactor.redactor import PiiRedactor


def main():

    parser = argparse.ArgumentParser(
        description="PII Redaction Tool"
    )

    parser.add_argument(
        "--input",
        default="input/Red Herring Prospectus.docx",
        help="Path to the input DOCX file (default: input/Red Herring Prospectus.docx)"
    )

    parser.add_argument(
        "--output",
        default="output/redacted.docx",
        help="Path to the output DOCX file (default: output/redacted.docx)"
    )

    args = parser.parse_args()

    detector = PiiDetector()
    redactor = PiiRedactor()

    document = load_document(args.input)
    paragraphs = get_text_blocks(document)

    total_entities = 0

    for paragraph in paragraphs:

        if not paragraph.text.strip():
            continue

        entities = detector.detect(paragraph.text)
        total_entities += len(entities)

        paragraph.text = redactor.redact(
            paragraph.text,
            entities,
        )

    save_document(
        document,
        args.output,
    )

    print("\n" + "=" * 60)
    print("PII REDACTION COMPLETED")
    print("=" * 60)
    print(f"Input Document   : {args.input}")
    print(f"Output Document  : {args.output}")
    print(f"Entities Detected: {total_entities}")
    print("=" * 60)


if __name__ == "__main__":
    main()
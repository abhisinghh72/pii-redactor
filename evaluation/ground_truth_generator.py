import json
from pathlib import Path

from docx import Document


class GroundTruthGenerator:
    """
    Interactive tool to create a ground truth file for evaluating
    the PII detector.
    """

    @staticmethod
    def read_docx(path: str) -> str:
        doc = Document(path)

        blocks = []

        for paragraph in doc.paragraphs:
            blocks.append(paragraph.text)

        for table in doc.tables:
            for row in table.rows:
                for cell in row.cells:
                    for paragraph in cell.paragraphs:
                        blocks.append(paragraph.text)

        return "\n".join(blocks)

    @staticmethod
    def find_all(text: str, pattern: str):
        """
        Returns every occurrence of pattern inside text.
        """

        start = 0

        while True:

            idx = text.find(pattern, start)

            if idx == -1:
                break

            yield idx

            start = idx + 1

    @staticmethod
    def context(text: str, start: int, end: int, window: int = 40):

        left = max(0, start - window)
        right = min(len(text), end + window)

        return text[left:right].replace("\n", " ")

    def generate(self, doc_path: str, output_json: str):

        text = self.read_docx(doc_path)

        entities = []

        print("=" * 70)
        print("GROUND TRUTH GENERATOR")
        print("=" * 70)

        while True:

            entity = input("\nEntity text (blank to finish): ").strip()

            if entity == "":
                break

            entity_type = input("Entity type: ").strip().upper()

            occurrences = list(self.find_all(text, entity))

            if not occurrences:
                print("\nEntity not found.\n")
                continue

            print(f"\nFound {len(occurrences)} occurrence(s)\n")

            for i, start in enumerate(occurrences, start=1):

                end = start + len(entity)

                print(f"[{i}]")
                print(self.context(text, start, end))
                print()

            selection = input(
                "Choose occurrence numbers "
                "(comma separated or 'all'): "
            ).strip()

            if selection.lower() == "all":

                chosen = range(len(occurrences))

            else:

                try:
                    chosen = [
                        int(x.strip()) - 1
                        for x in selection.split(",")
                    ]
                except ValueError:
                    print("Invalid selection.")
                    continue

            for index in chosen:

                start = occurrences[index]
                end = start + len(entity)

                entities.append(
                    {
                        "entity_type": entity_type,
                        "start": start,
                        "end": end,
                        "text": entity,
                    }
                )

                print(
                    f"Added -> "
                    f"{entity_type} "
                    f"({start}, {end})"
                )

        Path(output_json).write_text(
            json.dumps(entities, indent=4),
            encoding="utf-8",
        )

        print(
            f"\nSaved {len(entities)} entities "
            f"to {output_json}"
        )


if __name__ == "__main__":

    generator = GroundTruthGenerator()

    generator.generate(
        "evaluation/sample.docx",
        "evaluation/ground_truth.json",
    )
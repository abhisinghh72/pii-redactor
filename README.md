# PII Redaction System for Microsoft Word Documents

A modular Python application that automatically detects and redacts **Personally Identifiable Information (PII)** from Microsoft Word (`.docx`) documents.

The system combines **Microsoft Presidio**, **spaCy**, and **Faker** to identify sensitive information and replace it with realistic synthetic values while preserving the overall document structure.

The project also includes an evaluation pipeline that measures detection performance using **Precision**, **Recall**, and **F1 Score**.

---

## Features

- Hybrid PII detection using **Microsoft Presidio** and **spaCy**
- Detects multiple categories of Personally Identifiable Information
- Replaces detected entities with realistic fake values using **Faker**
- Maintains consistent replacements for repeated entities
- Preserves the overall structure of Microsoft Word documents
- Generates a fully redacted `.docx` file
- Includes an evaluation pipeline with Precision, Recall, and F1 Score
- Modular and extensible project architecture

---

## Technologies Used

- Python 3.11
- Microsoft Presidio
- spaCy
- Faker
- python-docx
- Regular Expressions (Regex)

---

## Supported PII Types

| Entity Type | Detection Method |
|--------------|------------------|
| Person Name | spaCy |
| Organization | spaCy |
| Location | spaCy |
| Email Address | Microsoft Presidio |
| Phone Number | Microsoft Presidio |
| Credit Card Number | Microsoft Presidio |
| Social Security Number (SSN) | Microsoft Presidio |
| IP Address | Microsoft Presidio |
| URL | Microsoft Presidio |
| Date / Time | Microsoft Presidio |
| Postal Address | Custom Regular Expression |

---

## Project Structure

```text
pii-redactor/
│
├── input/
│   └── Red Herring Prospectus.docx
│
├── output/
│   └── redacted.docx
│
├── evaluation/
│   ├── sample.docx
│   ├── ground_truth.json
│   ├── annotation_tool.py
│   ├── evaluator.py
│   └── results.json
│
├── src/
│   └── pii_redactor/
│       ├── detector.py
│       ├── replacer.py
│       ├── redactor.py
│       ├── document_utils.py
│       ├── entities.py
│       ├── metrics.py
│       ├── report.py
│       └── utils.py
│
├── main.py
├── requirements.txt
├── README.md
└── evaluation_report.md
```

---

## Installation

### Clone the repository

```bash
git clone https://github.com/<your-username>/pii-redactor.git
cd pii-redactor
```

### Create a virtual environment (Optional)

Using Conda:

```bash
conda create -n pii-redactor python=3.11
conda activate pii-redactor
```

Or using venv:

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Download the spaCy language model

```bash
python -m spacy download en_core_web_sm
```

---

## Usage

### Redact a Microsoft Word document

```bash
python main.py
```

By default, the application reads the input document from:

```text
input/Red Herring Prospectus.docx
```

and saves the redacted document to:

```text
output/redacted.docx
```

To process a different document:

```bash
python main.py --input "input/sample.docx" --output "output/sample_redacted.docx"
```

---

## Evaluation

Generate the initial ground truth annotations:

```bash
python -m evaluation.annotation_tool
```

Run the evaluator:

```bash
python -m evaluation.evaluator
```

Example output:

```text
============================================================
PII DETECTOR EVALUATION
============================================================
True Positives  : 42
False Positives : 24
False Negatives : 6
------------------------------------------------------------
Precision : 0.6364
Recall    : 0.8750
F1 Score  : 0.7368
Accuracy  : 0.5833
============================================================
```

Detailed evaluation results are saved to:

```text
evaluation/results.json
```

A detailed discussion of the evaluation is available in:

```text
evaluation_report.md
```

---

## Workflow

```text
            Input DOCX
                 │
                 ▼
      Read Word Document
                 │
                 ▼
      Detect PII Entities
    (Presidio + spaCy)
                 │
                 ▼
 Generate Fake Replacements
          (Faker)
                 │
                 ▼
 Replace Original Values
                 │
                 ▼
     Save Redacted DOCX
                 │
                 ▼
    Evaluate Performance
 (Precision • Recall • F1)
```

---

## Limitations

- Uses the generic spaCy English NER model rather than a domain-specific PII model.
- Address detection relies primarily on regular expressions.
- Some entity boundaries may extend across multiple lines.
- Paragraph-level replacement does not preserve character-level formatting inside Microsoft Word runs.
- Detection quality depends on the accuracy of the underlying NLP models.

---

## Future Improvements

- Train a custom Named Entity Recognition model for PII.
- Improve address detection using contextual parsing.
- Preserve formatting using run-level replacements.
- Reduce false positives through confidence-score filtering.
- Extend support to PDF and plain text documents.
- Add multilingual PII detection.

---

## Sample Output

After running the application:

- Original document remains unchanged.
- A fully redacted Microsoft Word document is generated.
- All detected PII is replaced with realistic synthetic values.
- Evaluation metrics are generated for performance analysis.

---

## Acknowledgements

This project makes use of the following open-source libraries:

- Microsoft Presidio
- spaCy
- Faker
- python-docx

---

## License

This project was developed as part of the **Scaler AI Labs Assignment** and is intended for educational purposes.